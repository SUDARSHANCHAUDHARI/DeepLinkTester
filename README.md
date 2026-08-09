<h1 align="center">DeepLinkTester</h1>

<p align="center">Fires a deep link / universal link into a running iOS simulator or a connected Android device to test navigation</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

> ⚠️ **v1.0 — written but not yet verified on-device.** Test on your machine before relying on it.

Fires a deep link / universal link into a running iOS simulator or a connected Android device to test navigation. Auto-detects platform from the flag. Stdlib only.

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="DeepLinkTester screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Clone the private repository, then run the documented commands from its root. Install any dependencies listed under Requirements.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/DeepLinkTester.git
cd DeepLinkTester
```

## Usage

```bash
python3 deeplink_tester.py ios  "myapp://profile/42"
python3 deeplink_tester.py android "myapp://profile/42" [--pkg com.you.app]
python3 deeplink_tester.py --about
```

## Requirements

- Python 3 (standard library only — no dependencies)

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**DeepLinkTester** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
