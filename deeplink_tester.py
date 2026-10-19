#!/usr/bin/env python3
"""
deeplink_tester.py — DeepLinkTester (SudarshanTechLabs)   [UNVERIFIED — test on your Mac]

Fires a deep link / universal link into a running iOS simulator or a connected Android
device to test navigation. Auto-detects platform from the flag. Stdlib only.

Usage:
  python3 deeplink_tester.py ios  "myapp://profile/42"
  python3 deeplink_tester.py android "myapp://profile/42" [--pkg com.you.app]
  python3 deeplink_tester.py --about
"""
import sys
import shlex
import argparse
import subprocess

ABOUT = ("\n  DeepLinkTester v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="DeepLinkTester — fire deep links")
    ap.add_argument("platform", choices=["ios", "android"])
    ap.add_argument("url")
    ap.add_argument("--pkg", default="", help="Android package (optional, targets the app)")
    a = ap.parse_args()

    if a.platform == "ios":
        r = subprocess.run(["xcrun", "simctl", "openurl", "booted", a.url],
                           capture_output=True, text=True)
    else:
        # adb shell joins its args and re-parses them in the device shell, so quote
        # anything user-supplied (&, ;, #, $, spaces in the URL would split it).
        cmd = ["adb", "shell", "am", "start", "-W", "-a", "android.intent.action.VIEW",
               "-d", shlex.quote(a.url)]
        if a.pkg:
            cmd += [shlex.quote(a.pkg)]
        r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode == 0:
        print(f"  ✓ fired: {a.url}")
        if r.stdout.strip():
            print("  " + r.stdout.strip().replace("\n", "\n  "))
    else:
        print(f"  failed: {r.stderr.strip() or r.stdout.strip()}")
        sys.exit(1)


if __name__ == "__main__":
    main()
