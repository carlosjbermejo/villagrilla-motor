#!/bin/bash
set -e
export TMPDIR=/Volumes/MotorVLC/tmp/
cd /Volumes/MotorVLC/VLCKit
# dispositivo + bibliotecas estáticas, con el guion oficial (sin recompilar VLC)
./compileAndBuildVLCKit.sh -r -l -n -v -a aarch64
xcodebuild archive -project VLCKit.xcodeproj -sdk iphonesimulator -configuration Release -scheme VLCKit -destination "generic/platform=iOS Simulator" -archivePath build/VLCKit-iphonesimulator.xcarchive ARCHS=arm64 IPHONEOS_DEPLOYMENT_TARGET=15.0 SKIP_INSTALL=no ONLY_ACTIVE_ARCH=NO
P=$PWD/build; rm -rf $P/final; mkdir $P/final
F=Products/Library/Frameworks/VLCKit.framework
xcodebuild -create-xcframework -framework $P/VLCKit-iphoneos.xcarchive/$F -debug-symbols $P/VLCKit-iphoneos.xcarchive/dSYMs/VLCKit.framework.dSYM -framework $P/VLCKit-iphonesimulator.xcarchive/$F -debug-symbols $P/VLCKit-iphonesimulator.xcarchive/dSYMs/VLCKit.framework.dSYM -output $P/final/VLCKit.xcframework
echo EMPAQUETADO
