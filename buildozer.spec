[app]
title = Funimate 12
package.name = funimate12
package.domain = org.ghadabibnhouran.funimate12
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 12.0
requirements = python3,kivy==2.3.0,imageio-ffmpeg
orientation = portrait
fullscreen = 0
android.permissions = READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,READ_MEDIA_VIDEO
android.api = 33
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 0
