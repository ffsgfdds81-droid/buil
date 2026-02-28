#!/usr/bin/env python3
"""
Build Android APK using python-for-android (p4a)
"""

import os
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def main():
    print("=" * 50)
    print("Simple Browser - Android Build")
    print("=" * 50)
    
    print("\nBuilding APK with python-for-android...")
    
    try:
        from pythonforandroid import build
        from pythonforandroid.util import android_api
        
        result = build(
            pkgs=['kivy'],
            app_name='SimpleBrowser',
            package_name='org.simplebrowser',
            version='1.0.0',
            distribution_name='simplebrowser',
            bootstrap='sdl2',
            android_api=34,
            ndk_api=21,
            debug=False,
        )
        
        print("\n" + "=" * 50)
        print("Build successful!")
        print("APK: bin/SimpleBrowser-1.0.0-arm64-v8a_armeabi-v7a-debug.apk")
        print("=" * 50)
        
    except TypeError as e:
        print(f"Error - wrong arguments: {e}")
        print("\nTrying alternative method...")
        build_alt()
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


def build_alt():
    """Alternative build method"""
    try:
        from pythonforandroid.recipe import Recipe
        from pythonforandroid.build import Context, Build
        
        ctx = Context.get()
        ctx.setup_dirs(".")
        ctx.bootstrap = ctx.bootstrap_class('sdl2')
        ctx.prepare_build_environment(
            package_name='org.simplebrowser',
            app_name='SimpleBrowser',
            version='1.0.0',
            android_api=34,
        )
        
        build = Build(ctx)
        build.build()
        
    except Exception as e:
        print(f"Alternative method failed: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
