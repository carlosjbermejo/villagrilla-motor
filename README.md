# Source code of the video engine used by Villagrilla IPTV

Código fuente del motor de vídeo que usa la app Villagrilla IPTV: VLCKit y libVLC, de VideoLAN, con dos piezas GPL quitadas. Licencia LGPL 2.1 o posterior. El archivo completo está en «Releases».

The complete source, with every third-party library, is the `.tar` file under **Releases**.

Modified VLCKit 4.0.0-b1 (commit 56354b86) with libVLC (VLC commit cecd7211ecbce4b76bfe2668c3789be6413a48dd). LGPL 2.1 or later.
Not made, endorsed or supported by VideoLAN.

**Changes, 29 December 2026**
- Removed the GPL `stream_out/cycle.c` module and the GPL yadif deinterlacer: `construccion/0001-*.patch` and `0002-*.patch` (already applied in `fuente/vlc-cecd7211e-con-cambios.tar.xz`).
- FFmpeg `libavutil/aarch64/crc.S`: same code, with the LGPL header FFmpeg gave it in December 2026 (`construccion/ffmpeg-crc-LGPL.S`).

**Contents**
- `fuente/`: VLC with the changes, VLCKit, and the source archives of every third-party library.
- `construccion/`: patches and build scripts. Built with Xcode 27.2 on an Apple silicon Mac. The scripts expect the VLCKit tree at `/Volumes/MotorVLC/VLCKit`, with VLC in `libvlc/vlc` and the library archives in `libvlc/vlc/contrib/tarballs`.
- Build tools needed: m4 1.4.19 (1.4.20 and 1.4.21 crash), Python 3.10 or later with ssl, and a `ninja` wrapper that unsets `MAKEFLAGS`.
- Steps: `construye.sh herramientas`, `construye.sh aparato`, `construye.sh simulador`, `empaqueta.sh`.
