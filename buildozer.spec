[app]
# (str) Title of your application
title = Python IDE

# (str) Package name
package.name = pythonide

# (str) Package domain (needed for android)
package.domain = org.kivy

# (str) Source code where the main.py live
source.dir = .

# (list) Application requirements
requirements = python3,kivy,requests

# (str) The version of the application
version = 0.1

# (str) The version code of the application
version.code = 1

# (list) Permissions
android.permissions = INTERNET, WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE

[buildozer]
# (int) Android API to use
android.api = 31

# (int) Android NDK version to use
android.ndk = 21b

# (str) Buildozer version
buildozer_version = 0.40.0

# (list) Python version
requirements = python3,kivy,requests