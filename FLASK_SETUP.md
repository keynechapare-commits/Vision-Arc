# Flask Setup Guide for VisionArc Studio

## Project Structure

Your Flask application now has the following structure:

```
VisionArc_Studio/
├── app.py                          # Flask application (main file)
├── requirements.txt                # Python dependencies
├── templates/                      # Jinja2 HTML templates
│   ├── base.html                   # Base template (header/footer)
│   ├── index.html                  # Home page
│   ├── about.html                  # About page
│   ├── services.html               # Services page
│   ├── portfolio.html              # Portfolio page
│   └── blog.html                   # Blog page
├── static/                         # Static files
│   ├── css/
│   │   ├── styles.css              # Main stylesheet
│   │   ├── blog.css                # Blog styles
│   │   └── responsive.css          # Responsive design
│   └── js/
│       ├── main.js                 # Main JavaScript
│       ├── blog.js                 # Blog functionality
│       └── flask-forms.js          # Form handling for Flask
└── README_FLASK.md                 # This file
```

## Installation Steps

### 1. Install Python Dependencies

Open PowerShell and run:

```powershell
cd "c:\Users\LENOVO\OneDrive\Desktop\VisionArc_Studio"
pip install -r requirements.txt
```

If you prefer a virtual environment (recommended):

```powershell
# Create virtual environment
python -m venv venv

# Activate it
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the Flask Application

```powershell
cd "c:\Users\LENOVO\OneDrive\Desktop\VisionArc_Studio"
python app.py
```

You should see output like:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### 3. Access the Website

Open your browser and go to: **http://localhost:5000**

---

## Features

### Routes Available

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Home page |
| `/about` | GET | About page |
| `/services` | GET | Services page |
| `/portfolio` | GET | Portfolio page |
| `/blog` | GET | Blog page |
| `/api/contact` | POST | Contact form submission |
| `/api/newsletter` | POST | Newsletter subscription |
| `/api/messages` | GET | Get all messages (admin) |
| `/api/subscribers` | GET | Get all subscribers (admin) |

### Form Submissions

All forms are now handled by Flask:

**Contact Form:**
- Sends POST request to `/api/contact`
- Returns JSON response
- Messages stored in memory (add database later)

**Newsletter:**
- Sends POST request to `/api/newsletter`
- Returns JSON response
- Email validation included

---

## IMPORTANT: Next Steps

### Move Original HTML Files (if keeping static version)

The original HTML files from the static folder should be moved or renamed:

```powershell
# Backup original files
cd "c:\Users\LENOVO\OneDrive\Desktop\VisionArc_Studio"
rename index.html index.html.old
rename about.html about.html.old
rename services.html services.html.old
rename portfolio.html portfolio.html.old
rename blog.html blog.html.old
```

### Create Template Files for About, Services, Portfolio, Blog

Since I've already created the base template and index.html template, you now need to create the other page templates:

1. **templates/about.html** - About page template
2. **templates/services.html** - Services page template
3. **templates/portfolio.html** - Portfolio page template
4. **templates/blog.html** - Blog page template

These should extend `base.html` like the `index.html` does.

### Move CSS and JS Files

```powershell
# Create directories if they don't exist
mkdir static\css -Force
mkdir static\js -Force

# Move files (if not already there)
move css\styles.css static\css\
move css\blog.css static\css\
move css\responsive.css static\css\
move js\main.js static\js\
move js\blog.js static\js\
```

---

## Development vs Production

### Development (Current)
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

### Production
```bash
pip install gunicorn
gunicorn app:app
```

---

## Troubleshooting

### Port Already in Use
```powershell
# Find process using port 5000
Get-NetTCPConnection -LocalPort 5000

# Kill the process
Stop-Process -Id <PID> -Force

# Or use different port in app.py:
app.run(debug=True, port=5001)
```

### Module Not Found
```powershell
# Make sure Flask is installed
pip install Flask
```

### Template Not Found
- Check that template files are in `templates/` folder
- Check filename spelling matches exactly
- Restart Flask app after adding templates

### CORS Issues
If calling API from different domain, add CORS:
```python
from flask_cors import CORS
CORS(app)
```

---

## Next Steps for Full Implementation

1. **Database Integration** - Store messages and subscribers
   ```python
   from flask_sqlalchemy import SQLAlchemy
   db = SQLAlchemy(app)
   ```

2. **Email Sending** - Send confirmation emails
   ```python
   from flask_mail import Mail, Message
   ```

3. **User Authentication** - Admin dashboard
   ```python
   from flask_login import LoginManager
   ```

4. **Caching** - Improve performance
   ```python
   from flask_caching import Cache
   ```

5. **Deployment** - Deploy to production
   - Heroku
   - PythonAnywhere
   - AWS
   - DigitalOcean

---

## File References

- **Main App**: `app.py`
- **Base Template**: `templates/base.html`
- **Form Handler**: `static/js/flask-forms.js`
- **Main JS**: `static/js/main.js`
- **Styles**: `static/css/styles.css`

---

## Testing the API

Use curl or Postman:

```bash
# Test contact form
curl -X POST http://localhost:5000/api/contact \
  -H "Content-Type: application/json" \
  -d '{"name":"John","email":"john@example.com","subject":"Test","message":"Hello"}'

# Test newsletter
curl -X POST http://localhost:5000/api/newsletter \
  -H "Content-Type: application/json" \
  -d '{"email":"subscriber@example.com"}'

# Get all messages
curl http://localhost:5000/api/messages

# Get all subscribers
curl http://localhost:5000/api/subscribers
```

---

**Created**: May 15, 2026  
**For**: VisionArc Studio
