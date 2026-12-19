# CART3R.Media — Direct Media Downloader

A green/black Kivy app for Android, desktop Linux, and other Kivy-supported platforms. It downloads **direct image/video file URLs** and saves the original file unchanged.

## Important scope

- Use only media you own or have permission to download.
- The app does not remove watermarks, strip attribution, bypass login/paywalls/DRM, or circumvent social-platform restrictions.
- A social post/share URL is not necessarily a direct media-file URL. Use an official export/API or a download link supplied by the platform or creator.
- The source file is saved as served by its origin; it is not edited.

## Project layout

```text
cart3r_media_downloader/
├── main.py
├── requirements.txt
├── buildozer.spec
└── README.md
```

## Run on desktop

Python 3.10–3.12 recommended.

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
python main.py
```

## Build Android APK (Linux)

Buildozer is best supported on Linux. On Ubuntu:

```bash
sudo apt update
sudo apt install -y git zip unzip openjdk-17-jdk python3-pip \
  python3-venv build-essential libffi-dev libssl-dev \
  autoconf libtool pkg-config zlib1g-dev
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip setuptools wheel
pip install buildozer cython
```

Place the project in a Linux filesystem (not `/mnt/c` under WSL), then run:

```bash
buildozer android debug
```

APK output is placed in `bin/`. Install on a connected Android device:

```bash
adb install -r bin/*.apk
```

For a release build, configure signing credentials and follow the current Buildozer/python-for-android release-signing documentation. Do not ship a debug-signed APK.

## Storage note

On Android, the app attempts to save under the shared `Download/CART3R Media` folder using the python-for-android storage helper. Depending on Android version and packaging configuration, scoped-storage rules may require replacing this with Android's Storage Access Framework (SAF) document picker for production distribution.

## Limitations

- The URL must resolve to a direct image/video file. HTML pages, social share pages, and playlists are rejected.
- Some hosts require cookies, authentication, signed headers, or official APIs; this simple app intentionally does not bypass those protections.
- The downloader streams data in chunks and avoids loading the whole file into RAM.
- Add host-specific official API integrations only where permitted by the provider's developer terms.
