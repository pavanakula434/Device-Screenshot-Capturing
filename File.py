import subprocess
import time
import os

DEVICE = "emulator-5554"
ADB = "adb"

# Screenshot destination on your computer
SAVE_FOLDER = "Screenshots"
os.makedirs(SAVE_FOLDER, exist_ok=True)

SCREENSHOT_NAME = "youtube_screenshot.png"
LOCAL_PATH = os.path.join(SAVE_FOLDER, SCREENSHOT_NAME)
DEVICE_PATH = "/sdcard/Download/youtube_screenshot.png"


def run_adb(command):
    return subprocess.run(
        [ADB, "-s", DEVICE] + command,
        capture_output=True,
        text=True
    )


try:
    # Step 1: Check device connection
    print("\n1. Checking emulator connection...")

    result = run_adb(["get-state"])

    if result.returncode != 0 or result.stdout.strip() != "device":
        raise Exception("Emulator is not connected!")

    print("Emulator connected successfully!")

    # Step 2: Open YouTube
    print("\n2. Opening YouTube...")

    result = run_adb([
        "shell", "monkey",
        "-p", "com.google.android.youtube",
        "-c", "android.intent.category.LAUNCHER",
        "1"
    ])

    if result.returncode != 0:
        raise Exception("Unable to launch YouTube!")

    print("YouTube opened successfully!")

    # Step 3: Wait for YouTube to load
    print("\n3. Waiting for YouTube to load...")
    time.sleep(15)

    # Step 4: Take screenshot
    print("\n4. Capturing screenshot...")

    result = run_adb([
        "shell", "screencap", "-p", DEVICE_PATH
    ])

    if result.returncode != 0:
        raise Exception("Screenshot capture failed!")

    print("Screenshot captured!")

    # Step 5: Pull screenshot to computer
    print("\n5. Pulling screenshot to computer...")

    result = run_adb([
        "pull", DEVICE_PATH, LOCAL_PATH
    ])

    if result.returncode != 0:
        raise Exception("Screenshot pull failed!")

    print("Screenshot saved successfully!")
    print("Location:", os.path.abspath(LOCAL_PATH))

finally:
    # Step 6: Return to Android home screen
    print("\n6. Returning to Android home screen...")

    result = run_adb([
        "shell", "input", "keyevent", "3"
    ])

    if result.returncode == 0:
        print("Emulator returned to home screen!")

    print("\nAutomation completed!")