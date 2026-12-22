import subprocess
import time
import os

DEVICE = "emulator-5554"
ADB = "adb"

# Computer destination path
LOCAL_PATH = r"C:\Users\DELL\GitProj\youtube_screen.png"

# Android device screenshot path
DEVICE_PATH = "/sdcard/Download/youtube_screen.png"


def run_adb(command):
    return subprocess.run(
        [ADB, "-s", DEVICE] + command,
        capture_output=True,
        text=True
    )


try:
    # 1. Check device connection
    print("\n1. Checking emulator connection...")

    result = run_adb(["get-state"])

    if result.returncode != 0 or result.stdout.strip() != "device":
        raise Exception("Emulator is not connected!")

    print("Emulator connected successfully!")

    # 2. Open YouTube
    print("\n2. Opening YouTube...")

    result = run_adb([
        "shell", "monkey",
        "-p", "com.google.android.youtube",
        "-c", "android.intent.category.LAUNCHER",
        "1"
    ])

    if result.returncode != 0:
        raise Exception("Unable to open YouTube!")

    print("YouTube opened successfully!")

    # 3. Wait for YouTube
    print("\n3. Waiting for YouTube to load...")
    time.sleep(15)

    # 4. Capture screenshot
    print("\n4. Taking screenshot...")

    result = run_adb([
        "shell", "screencap", "-p", DEVICE_PATH
    ])

    if result.returncode != 0:
        raise Exception("Screenshot capture failed!")

    print("Screenshot captured successfully!")

    # 5. Pull screenshot to computer
    print("\n5. Pulling screenshot to computer...")

    result = run_adb([
        "pull", DEVICE_PATH, LOCAL_PATH
    ])

    if result.returncode != 0:
        raise Exception("Screenshot pull failed!")

    print("Screenshot saved at:", LOCAL_PATH)

    # 6. Return to home screen
    print("\n6. Returning to home screen...")

    result = run_adb([
        "shell", "input", "keyevent", "3"
    ])

    if result.returncode == 0:
        print("Returned to Android home screen!")

    print("\nAutomation completed successfully!")

except Exception as e:
    print("ERROR:", e)

finally:
    pass