[app]

title = Mon Application
package.name = monapplication
package.domain = org.exemple

source.dir = app
source.include_exts = py,kv,png,jpg,jpeg,webp,gif,atlas,ttf,otf,mp3,wav,ogg,json,txt,csv,xml,db,sqlite
source.exclude_dirs = .git,__pycache__,venv,.venv,tests,bin

version = 0.1.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

# Permissions Android : ajoute uniquement celles dont ton application a besoin.
# android.permissions = INTERNET

android.archs = arm64-v8a
android.api = 35
android.ndk = 28c
android.accept_sdk_license = True

# Le workflow GitHub configure automatiquement les chemins du SDK/NDK
# et désactive leur mise à jour automatique pour conserver les versions stables.

[buildozer]

log_level = 2
warn_on_root = 1
