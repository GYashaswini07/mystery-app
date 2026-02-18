🎭 MYSTERY INDIA - Explore Haunted Locations
================================================

A beautiful Flask web application for exploring mysterious and haunted places 
across India with user authentication and responsive design.

🚀 QUICK START (Any Machine)
============================

Option 1: ONE CLICK (Windows Users)
   1. Double-click: run.bat
   2. Open: http://localhost:5000
   Done! ✅

Option 2: ONE CLICK (Mac/Linux Users)
   1. Open Terminal in this folder
   2. Run: chmod +x run.sh && ./run.sh
   3. Open: http://localhost:5000
   Done! ✅

Option 3: Manual Setup (All Platforms)
   1. Install dependencies:
      python -m pip install -r requirements.txt
   
   2. Initialize database:
      python init_db.py
      python fetch_places.py
   
   3. Run the app:
      python app.py
   
   4. Open browser to: http://localhost:5000

⚙️ REQUIREMENTS
===============
- Python 3.8 or higher
- Flask 3.0.0
- SQLite (included with Python)

📁 PROJECT STRUCTURE
====================
mystery_appp/
├── run.bat                 ← Click here (Windows)
├── run.sh                  ← Click here (Mac/Linux)
├── setup_and_run.py        ← Universal setup script
├── requirements.txt        ← Dependencies list
├── app.py                  ← Main application
├── init_db.py             ← Database initialization
├── fetch_places.py        ← Load sample data
├── database.db            ← SQLite database (auto-created)
├── help.txt               ← Detailed documentation
├── static/
│   └── css/
│       └── style.css      ← All styling
└── templates/             ← All HTML pages
    ├── base.html
    ├── landing.html
    ├── login.html
    ├── register.html
    ├── home.html
    ├── places.html
    ├── place_detail.html
    ├── profile.html
    ├── explore.html
    └── 404.html

✨ FEATURES
===========
✓ User registration and login
✓ Browse mysterious places by state
✓ Detailed place information with images
✓ User profile page
✓ Beautiful dark theme with animations
✓ Fully responsive design
✓ Works on Windows, Mac, and Linux

🔐 TEST ACCOUNT
===============
You can create any account you want! No validation required.
Just register with any username, email, and password.

🎨 SAMPLE DATA
==============
4 Indian States:
- Andhra Pradesh
- Telangana
- Rajasthan
- West Bengal

Each state has haunted places with descriptions and images.

📖 DOCUMENTATION
=================
For detailed documentation, see: help.txt

🐛 TROUBLESHOOTING
==================

Issue: "Python not found"
Solution: Install Python from python.org

Issue: Flask not installing
Solution: Try: python -m pip install --upgrade pip
          Then: python -m pip install Flask

Issue: Port 5000 already in use
Solution: Close other Flask apps or edit app.py to use different port

Issue: Old login page showing
Solution: Open incognito/private browser window

Issue: Database error
Solution: Delete database.db and run:
          python init_db.py
          python fetch_places.py

💡 CUSTOMIZATION
================
Edit these files to customize:
- static/css/style.css      → Change colors, fonts, layout
- templates/                → Change HTML structure
- app.py                    → Change routes, logic
- fetch_places.py          → Add more places

🌐 DEPLOY TO INTERNET (Optional)
=================================
To run online instead of localhost, use:
- Heroku (free tier available)
- PythonAnywhere (easy, no Docker needed)
- AWS, Google Cloud, Azure

👨‍💻 AUTHOR
==========
Created with ❤️ for exploring mysteries!

📝 VERSION
==========
v2.0 - Universal Portable Version
- Works on any machine
- No path issues
- One-click launch

Happy exploring! 👻
