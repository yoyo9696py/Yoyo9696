import subprocess
import sys
import os

def build_exe():
    """Build yoyo9696.exe using PyInstaller"""
    
    print("🔨 Building Yoyo9696.exe...")
    print("=" * 50)
    
    command = [
        sys.executable, '-m', 'pyinstaller',
        '--onefile',
        '--windowed',
        '--name=yoyo9696',
        '--add-data=yoyo_output:yoyo_output',
        'main.py'
    ]
    
    result = subprocess.run(command)
    
    print("=" * 50)
    if result.returncode == 0:
        print("✅ SUCCESS! Your yoyo9696.exe is ready!")
        print("📁 Location: dist/yoyo9696.exe")
    else:
        print("❌ Build failed. Check the error above.")

if __name__ == "__main__":
    build_exe()
