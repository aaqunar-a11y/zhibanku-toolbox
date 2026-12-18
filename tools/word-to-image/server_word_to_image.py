# -*- coding: utf-8 -*-
"""Word 转图片后端：docx -> LibreOffice -> PDF -> PyMuPDF 渲染 PNG。

流程：
  1) POST /api/word-to-image  (multipart: file=.docx, scale=1|2|3)
     - 校验 .docx（PK 头）、大小 <= 20MB
     - 用 LibreOffice headless 转 PDF（每次独立 UserInstallation，全局串行锁保护 2 核机器）
     - PyMuPDF 按 dpi = 96*scale 渲染每页 PNG，存到临时任务目录
     - 返回 {ok, job, count, pages:[{w,h,url}]}
  2) GET /api/word-to-image/page/{job}/{name} 返回单页 PNG
  任务目录默认 30 分钟过期，新的请求到来时顺带清理过期任务。
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import threading
import time
import uuid

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse

router = APIRouter()

JOBS_DIR = os.path.join(tempfile.gettempdir(), "zbk_wti_jobs")
JOB_TTL = 1800
MAX_SIZE = 20 * 1024 * 1024
ALLOWED_SCALES = (1, 2, 3)
_CONV_LOCK = threading.Lock()


def _cleanup_old_jobs():
    try:
        now = time.time()
        if not os.path.isdir(JOBS_DIR):
            return
        for name in os.listdir(JOBS_DIR):
            p = os.path.join(JOBS_DIR, name)
            try:
                if os.path.isdir(p) and now - os.path.getmtime(p) > JOB_TTL:
                    shutil.rmtree(p, ignore_errors=True)
            except Exception:
                pass
    except Exception:
        pass


def _convert_docx_to_pdf(inpath: str, jdir: str) -> str:
    env = dict(os.environ)
    env["HOME"] = jdir
    profile = "file://" + os.path.join(jdir, "lo_profile")
    cmd = [
        "soffice", "--headless", "--norestore", "--nolockcheck", "--nodefault",
        "-env:UserInstallation=" + profile,
        "--convert-to", "pdf", "--outdir", jdir, inpath,
    ]
    with _CONV_LOCK:
        subprocess.run(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=150)
    pdf = os.path.join(jdir, "in.pdf")
    if not os.path.isfile(pdf) or os.path.getsize(pdf) < 500:
        raise RuntimeError("PDF 转换失败（文档可能损坏或格式不受支持）")
    return pdf


@router.post("/api/word-to-image")
async def word_to_image_api(request: Request):
    res = await _word_to_image_impl(request)
    return JSONResponse(res, headers={"Access-Control-Allow-Origin": "*"})


async def _word_to_image_impl(request: Request):
    form = await request.form()
    up = form.get("file")
    try:
        scale = int(str(form.get("scale", "2")))
    except Exception:
        scale = 2
    if scale not in ALLOWED_SCALES:
        scale = 2
    if not up or not hasattr(up, "read"):
        return {"ok": False, "msg": "缺少文件"}
    fname = (getattr(up, "filename", "") or "").lower()
    if not fname.endswith(".docx"):
        return {"ok": False, "msg": "仅支持 .docx 格式的 Word 文档"}
    data = await up.read()
    if not data:
        return {"ok": False, "msg": "文件为空"}
    if len(data) > MAX_SIZE:
        return {"ok": False, "msg": "文件超过 20MB 限制"}
    if data[:2] != b"PK":
        return {"ok": False, "msg": "文件不是有效的 .docx 文档"}

    _cleanup_old_jobs()
    job = uuid.uuid4().hex[:16]
    jdir = os.path.join(JOBS_DIR, job)
    os.makedirs(jdir, exist_ok=True)
    inpath = os.path.join(jdir, "in.docx")
    with open(inpath, "wb") as f:
        f.write(data)
    try:
        pdf = _convert_docx_to_pdf(inpath, jdir)
    except Exception as e:  # noqa: BLE001
        shutil.rmtree(jdir, ignore_errors=True)
        return {"ok": False, "msg": "转换失败：%s" % (str(e)[:120],)}

    try:
        import pymupdf as fitz
        doc = fitz.open(pdf)
        dpi = 96 * scale
        # 去掉末尾只有页眉页脚/完全空白的多余页
        page_ids = list(range(doc.page_count))
        while len(page_ids) > 1:
            pg = doc[page_ids[-1]]
            try:
                txt = pg.get_text().strip()
            except Exception:
                txt = ""
            try:
                infos = pg.get_image_info() or []
            except Exception:
                infos = []
            if len(txt) < 25 and not infos:
                page_ids.pop()
            else:
                break
        pages = []
        for i in page_ids:
            pix = doc[i].get_pixmap(dpi=dpi, alpha=False)
            png = pix.tobytes("png")
            name = "p%03d.png" % i
            with open(os.path.join(jdir, name), "wb") as f:
                f.write(png)
            pages.append({"w": pix.width, "h": pix.height,
                          "url": "/api/word-to-image/page/%s/%d" % (job, i)})
        doc.close()
        if not pages:
            raise RuntimeError("文档没有页面")
        return {"ok": True, "job": job, "count": len(pages), "pages": pages}
    except Exception as e:  # noqa: BLE001
        shutil.rmtree(jdir, ignore_errors=True)
        return {"ok": False, "msg": "生成图片失败：%s" % (str(e)[:120],)}


@router.get("/api/word-to-image/page/{job}/{idx}")
def word_to_image_page(job: str, idx: int):
    if not job or len(job) != 16 or any(c not in "0123456789abcdef" for c in job):
        raise HTTPException(status_code=404)
    if idx < 0 or idx > 500:
        raise HTTPException(status_code=404)
    p = os.path.join(JOBS_DIR, job, "p%03d.png" % idx)
    if not os.path.isfile(p):
        raise HTTPException(status_code=404)
    return FileResponse(p, media_type="image/png", headers={"Access-Control-Allow-Origin": "*"})
