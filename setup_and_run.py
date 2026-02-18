#!/usr/bin/env python3
"""
Universal setup and run script for Mystery India App
Works on Windows, Mac, and Linux
"""

import subprocess
import sys
import os

def run_command(cmd, description):
    """Run a command and handle errors"""
    print(f"\n{'='*60}")
    print(f"📦 {description}")
    print(f"{'='*60}")
    try:
        subprocess.run(cmd, shell=True, check=True)
        print(f"✅ {description} - SUCCESS\n")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - FAILED")
        print(f"Error: {e}\n")
        return False

def main():
    print("\n" + "="*60)
    print("🎭 MYSTERY INDIA - Universal Setup")
    print("="*60)
    
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    print(f"📂 Project folder: {script_dir}")
    
    # Step 1: Install dependencies
    if not run_command(
        f"{sys.executable} -m pip install -r requirements.txt",
        "Installing dependencies from requirements.txt"
    ):
        print("⚠️  Attempting manual Flask installation...")
        if not run_command(
            f"{sys.executable} -m pip install Flask",
            "Manual Flask installation"
        ):
            print("❌ Failed to install Flask. Please install manually:")
            print(f"   {sys.executable} -m pip install Flask")
            return False
    
    # Step 2: Initialize database
    if os.path.exists("database.db"):
        response = input("\n🗄️  Database exists. Reinitialize? (y/n): ").strip().lower()
        if response == 'y':
            run_command(
                f"{sys.executable} init_db.py",
                "Initializing database"
            )
    else:
        run_command(
            f"{sys.executable} init_db.py",
            "Initializing database"
        )
    
    # Step 3: Load sample data
    run_command(
        f"{sys.executable} fetch_places.py",
        "Loading sample data"
    )
    
    # Step 4: Start Flask app
    print("\n" + "="*60)
    print("🚀 Starting Mystery India App")
    print("="*60)
    print("\n✅ App is running at: http://localhost:5000")
    print("🔗 Open this URL in your browser")
    print("\n💡 Press Ctrl+C to stop the server\n")
    print("="*60 + "\n")
    
    run_command(
        f"{sys.executable} app.py",
        "Running Flask application"
    )

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 App stopped by user")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
