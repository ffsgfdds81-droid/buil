#!/usr/bin/env python3
"""
Build script for Simple Browser Android app

NOTE: Buildozer requires Linux to build Android apps.
On Windows, use one of these options:

1. WSL (Windows Subsystem for Linux):
   wsl --install -d Ubuntu
   cd android
   pip install -r requirements.txt
   buildozer android debug

2. GitHub Actions (automatic build):
   Push code to GitHub, APK will be built automatically

3. This script tries to use python-for-android directly
"""

import os
import sys
import subprocess

def check_platform():
    if sys.platform == 'win32':
        print("ERROR: Buildozer requires Linux to build Android apps.")
        print("")
        print("Options to build on Windows:")
        print("1. Use WSL: wsl --install -d Ubuntu")
        print("2. Use GitHub Actions (push to GitHub)")
        print("")
        print("If using WSL, run these commands in Ubuntu:")
        print("  cd android")
        print("  pip install -r requirements.txt")
        print("  buildozer android debug")
        return False
    return True


def try_p4a_build():
    """Try python-for-android build"""
    try:
        from pythonforandroid import bdistapk
        bdistapk.main([
            '--package', 'org.simplebrowser',
            '--name', 'SimpleBrowser', 
            '--version', '1.0.0',
            '--bootstrap', 'sdl2',
            '--requirements', 'kivy',
            '--android-api', '34',
            '--ndk-api', '21',
            'debug'
        ])
        return True
    except Exception as e:
        print(f"python-for-android error: {e}")
        return False


def try_gradle_build():
    """Try direct Gradle build"""
    print("\nTrying Gradle build...")
    
    android_dir = os.path.join(os.path.dirname(__file__), 'android_project')
    
    if not os.path.exists(android_dir):
        os.makedirs(android_dir)
        create_gradle_project(android_dir)
    
    try:
        result = subprocess.run(
            ['./gradlew', 'assembleDebug'],
            cwd=android_dir,
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print("Build successful!")
            return True
    except FileNotFoundError:
        pass
    
    return False


def create_gradle_project(android_dir):
    """Create a minimal Android project with Python"""
    print(f"Creating Gradle project in {android_dir}")
    # This would require setting up a proper Android project


def main():
    print("=" * 50)
    print("Simple Browser - Android Build")
    print("=" * 50)
    
    if not check_platform():
        return 1
    
    print("\nAttempting to build...")
    
    if try_p4a_build():
        print("\nBuild successful!")
        return 0
    
    if try_gradle_build():
        return 0
    
    print("\n" + "=" * 50)
    print("Manual build required.")
    print("Please use WSL or Linux to build:")
    print("  pip install -r requirements.txt")
    print("  buildozer android debug")
    print("=" * 50)
    
    return 1


if __name__ == '__main__':
    sys.exit(main())
