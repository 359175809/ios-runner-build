# -*- coding: utf-8 -*-
"""云 Mac 构建时拉取带图标管理 App 的资源与源码（Swift/HTML/图标）。"""
import urllib.request
import zipfile
import io
import os

URL = "http://43.136.218.175/console/host_app_bundle.zip"
ROOT = os.path.dirname(os.path.abspath(__file__))
data = urllib.request.urlopen(URL, timeout=60).read()
with zipfile.ZipFile(io.BytesIO(data)) as z:
    for name in z.namelist():
        if ".." in name or name.startswith("/"):
            continue
        dst = os.path.join(ROOT, name)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, "wb") as f:
            f.write(z.read(name))
        print("GEN", name, os.path.getsize(dst))
