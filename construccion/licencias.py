#!/usr/bin/env python3 -I
"""Junta las licencias permisivas de las bibliotecas que van dentro del motor. Uso: licencias.py <fuente/bibliotecas> <salida.txt>"""
import sys, tarfile, glob, os
B = [("dav1d","dav1d-",["COPYING"]),("FLAC","flac-",["COPYING.Xiph"]),("FreeType","freetype-",["docs/FTL.TXT"]),("glad","glad-",["LICENSE"]),
("GSM 06.10","gsm-",["COPYRIGHT"]),("HarfBuzz","harfbuzz-",["COPYING"]),("libarchive","libarchive-",["COPYING"]),("libaribcaption","libaribcaption-",["LICENSE"]),
("libass","libass-",["COPYING"]),("libebur128","libebur128-",["COPYING"]),("Libgcrypt (partes con otra licencia)","libgcrypt-",["LICENSES"]),
("libjpeg-turbo","libjpeg-turbo-",["LICENSE.md"]),("ModPlug","libmodplug-",["COPYING"]),("libmysofa","libmysofa-",["LICENSE"]),("libnfs","libnfs-",["COPYING","LICENCE-BSD.txt"]),
("Ogg","libogg-",["COPYING"]),("libsmb2 (partes con otra licencia)","libsmb2-",["libdcerpc/COPYING"]),("libpng","libpng-",["LICENSE"]),("librist","librist-",["COPYING"]),("libssh2","libssh2-",["COPYING"]),("Theora","libtheora-1",["COPYING","LICENSE"]),
("Vorbis","libvorbis-",["COPYING"]),("libvpx","libvpx-",["LICENSE"]),("libxml2","libxml2-",["Copyright"]),("OpenAPV","openapv-",["LICENSE"]),("OpenJPEG","openjpeg-",["LICENSE"]),
("Opus","opus-",["COPYING"]),("pupnp","pupnp-",["COPYING"]),("RNNoise","rnnoise-",["COPYING"]),("Speex","speex-",["COPYING"]),("SpeexDSP","speexdsp-",["COPYING"]),
("utfcpp","utfcpp-",["LICENSE"]),("Vulkan-Headers","Vulkan-Headers-",["LICENSE.md","LICENSES/MIT.txt"]),("zlib","zlib-",["LICENSE"]),("ZVBI (src/ure.c)","zvbi-",["src/ure.c"])]
out = []
for nombre, pre, fich in B:
    p = [x for x in glob.glob(os.path.join(sys.argv[1], pre + "*")) if ".tar" in x]
    assert len(p) == 1, (nombre, p)
    with tarfile.open(p[0]) as t:
        m = {}
        faltan = set(fich)
        for x in t:
            c = x.name[2:] if x.name.startswith("./") else x.name
            c = c.split("/", 1)[-1]
            if c in faltan and x.isfile():
                m[c] = t.extractfile(x).read()
                try: m[c] = m[c].decode("utf-8")
                except UnicodeDecodeError: m[c] = m[c].decode("latin-1")
                m[c] = m[c].replace("\r", "").replace("\f", ""); faltan.discard(c)
                if not faltan: break
    assert not faltan, (nombre, faltan)
    if nombre.startswith("ZVBI"): m["src/ure.c"] = m["src/ure.c"].split("*/")[0].replace("/*", "").replace("\n * ", "\n").replace("\n *", "\n")
    out.append("@@@@ " + nombre + "\n" + "\n\n".join(m[f].strip() for f in fich))
open(sys.argv[2], "w").write("\n".join(out) + "\n")
for o in out: print(len(o), o.split("\n")[0], "|", " ".join(o.split("\n")[1:6])[:110])
