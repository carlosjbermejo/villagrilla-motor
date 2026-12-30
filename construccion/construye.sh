#!/bin/bash
# uso: construye.sh herramientas|aparato|simulador
V=/Volumes/MotorVLC/VLCKit/libvlc/vlc
export TMPDIR=/Volumes/MotorVLC/tmp/; mkdir -p $TMPDIR
export PATH="$V/extras/tools/build/bin:/usr/bin:/bin:/usr/sbin:/sbin"
unset MAKEFLAGS
SDK=$(xcrun --sdk iphoneos --show-sdk-version)
case $1 in
 herramientas) cd $V/extras/tools && ./bootstrap && make ;;
 aparato) mkdir -p $V/build-iphoneos-arm64 && cd $V/build-iphoneos-arm64 && ../extras/package/apple/build.sh --arch=aarch64 --sdk=iphoneos$SDK --disable-debug -j6 ;;
 simulador) mkdir -p $V/build-iphonesimulator-arm64 && cd $V/build-iphonesimulator-arm64 && ../extras/package/apple/build.sh --arch=aarch64 --sdk=iphonesimulator$SDK --disable-debug -j6 ;;
esac
echo "RESULTADO $1: $?"; df -h ~ /Volumes/MotorVLC | tail -2
