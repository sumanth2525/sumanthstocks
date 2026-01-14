#!/usr/bin/env python3
"""
Startup script for SumanthStocks
Runs both backend and frontend servers
"""

import subprocess
import sys
import os
import time
from threading import Thread

def run_backend():
    """Run the Flask backend server"""
    print("Starting backend server...")
    os.chdir('backend')
    subprocess.run([sys.executable, 'app.py'])

def run_frontend():
    """Run the React frontend server"""
    print("Starting frontend server...")
    os.chdir('frontend')
    subprocess.run(['npm', 'start'])

def main():
    print("🚀 Starting SumanthStocks...")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists('backend') or not os.path.exists('frontend'):
        print("❌ Error: Please run this script from the project root directory")
        print("   Make sure 'backend' and 'frontend' folders exist")
        sys.exit(1)
    
    # Check if dependencies are installed
    if not os.path.exists('frontend/node_modules'):
        print("📦 Installing frontend dependencies...")
        os.chdir('frontend')
        subprocess.run(['npm', 'install'])
        os.chdir('..')
    
    if not os.path.exists('backend/venv'):
        print("📦 Creating Python virtual environment...")
        os.chdir('backend')
        subprocess.run([sys.executable, '-m', 'venv', 'venv'])
        os.chdir('..')
    
    print("✅ Dependencies ready!")
    print("🌐 Backend will run on: http://localhost:5000")
    print("🎨 Frontend will run on: http://localhost:3000")
    print("=" * 50)
    
    # Start servers in separate threads
    backend_thread = Thread(target=run_backend)
    frontend_thread = Thread(target=run_frontend)
    
    backend_thread.start()
    time.sleep(2)  # Give backend time to start
    frontend_thread.start()
    
    try:
        backend_thread.join()
        frontend_thread.join()
    except KeyboardInterrupt:
        print("\n🛑 Shutting down servers...")
        sys.exit(0)

if __name__ == '__main__':
    main()
