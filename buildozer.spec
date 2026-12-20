[app]

title = Tic Tac Toe
package.name = tictactoe
package.domain = org.test

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 0.1
requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.api = 36
android.minapi = 21
android.ndk = 29
android.accept_sdk_license = True
android.skip_update = True
android.archs = arm64-v8a
p4a.branch = develop

[buildozer]

log_level = 2
warn_on_root = 1

