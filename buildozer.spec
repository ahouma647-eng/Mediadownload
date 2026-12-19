[app]
title = CART3R Media
package.name = cartermedia
package.domain = com.carter
source.dir = .
source.include_exts = py,kv,png,jpg,atlas,txt
version = 1.0.0
requirements = python3,kivy==2.3.1,requests
orientation = portrait
fullscreen = 0
android.api = 35
android.minapi = 23
android.permissions = INTERNET
android.private_storage = True
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
