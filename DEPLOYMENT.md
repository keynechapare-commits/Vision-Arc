# VisionArc Studio - Flask Web Application
## Complete Setup & Deployment Guide

---

## ✅ Project Status

Your VisionArc Studio website has been successfully converted to a Flask application with full Jinja2 template support, API endpoints, and professional architecture.

### What's Been Created:

✓ **Flask Backend** (`app.py`)
- 5 main routes (home, about, services, portfolio, blog)
- 4 API endpoints (contact form, newsletter subscription)
- Error handlers (404, 500)
- JSON response handling

✓ **Jinja2 Templates** (7 files)
- `base.html` - Base template with navigation and footer
- `index.html` - Home page with all features
- `about.html` - About company, team, values
- `services.html` - Services offered with pricing
- `portfolio.html` - Project showcase with filtering
- `blog.html` - Blog with categories and search
- `404.html` & `500.html` - Error pages

✓ **Static Assets**
- `static/css/` - Complete stylesheets (styles.css, blog.css, responsive.css)
- `static/js/` - JavaScript files (main.js, blog.js, portfolio-filter.js, flask-forms.js)

✓ **Documentation**
- `requirements.txt` - Python dependencies
- `FLASK_SETUP.md` - Quick setup guide
- `DEPLOYMENT.md` - Production deployment guide (this file)

---

## 🚀 Quick Start (5 Minutes)

### Step 1: Install Dependencies
```powershell
cd "c:\Users\LENOVO\OneDrive\Desktop\VisionArc_Studio"
pip install -r requirements.txt
```

### Step 2: Run the Application
```powershell
python app.py
```

You'll see:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Step 3: Open in Browser
Navigate to: **http://localhost:5000**

---

## 📁 Project Structure

```
VisionArc_Studio/
├── app.py                              # Flask application
├── requirements.txt                    # Python dependencies
├── FLASK_SETUP.md                     # Quick setup
├── DEPLOYMENT.md                      # This file
│
├── templates/                          # Jinja2 HTML files
│   ├── base.html                       # Base template (header/footer)
│   ├── index.html                      # Home page
│   ├── about.html                      # About page
│   ├── services.html                   # Services page
│   ├── portfolio.html                  # Portfolio page
│   ├── blog.html                       # Blog page
│   ├── 404.html                        # 404 error page
│   └── 500.html                        # 500 error page
│
├── static/                             # Static files (CSS, JS, images)
│   ├── css/
│   │   ├── styles.css                  # Main stylesheet (~1800 lines)
│   │   ├── blog.css                    # Blog styles (~600 lines)
│   │   └── responsive.css              # Responsive design (~700 lines)
│   └── js/
│       ├── main.js                     # Main interactive features
│       ├── blog.js                     # Blog functionality
│       ├── portfolio-filter.js         # Portfolio filtering
│       └── flask-forms.js              # Form API handling
│
└── README.md                           # Project documentation
```

---

## 🔌 API Endpoints

### Form Submissions

#### POST `/api/contact`
Submit contact form data.

**Request:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "subject": "Project Inquiry",
  "message": "I'd like to discuss..."
}
```

**Response:**
```json
{
  "success": true,
  "message": "Thank you! Your message has been sent successfully.",
  "data": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "subject": "Project Inquiry",
    "message": "I'd like to discuss...",
    "timestamp": "2026-05-15 14:30:00"
  }
}
```

#### POST `/api/newsletter`
Subscribe to newsletter.

**Request:**
```json
{
  "email": "subscriber@example.com"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Successfully subscribed! Check your email for confirmation."
}
```

### Admin Endpoints

#### GET `/api/messages`
Retrieve all contact messages (for admin).

**Response:**
```json
{
  "messages": [
    {
      "id": 1,
      "name": "John Doe",
      "email": "john@example.com",
      "subject": "Project Inquiry",
      "message": "Message content...",
      "timestamp": "2026-05-15 14:30:00"
    }
  ]
}
```

#### GET `/api/subscribers`
Retrieve all newsletter subscribers (for admin).

**Response:**
```json
{
  "subscribers": ["email1@example.com", "email2@example.com"],
  "count": 2
}
```

---

## 🛠️ Configuration

### Development Configuration
Default in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

- **Debug Mode**: ON (auto-reload on code changes)
- **Host**: 0.0.0.0 (accessible from any machine on network)
- **Port**: 5000

### Custom Port
Edit `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=8000)  # Use port 8000
```

---

## 📦 Production Deployment

### Option 1: Heroku (Free Alternative Available)

**1. Install Heroku CLI**
```powershell
choco install heroku-cli
```

**2. Login to Heroku**
```bash
heroku login
```

**3. Create app**
```bash
heroku create your-visionarc-studio
```

**4. Deploy**
```bash
git push heroku main
```

### Option 2: PythonAnywhere (Easy, Free tier available)

1. Go to [www.pythonanywhere.com](https://www.pythonanywhere.com)
2. Create account
3. Upload files
4. Configure WSGI application
5. Enable web app

### Option 3: AWS with Elastic Beanstalk

```bash
pip install awsebcli-ce
eb init
eb create visionarc-environment
eb deploy
```

### Option 4: DigitalOcean Droplet

**1. Create droplet with Ubuntu**

**2. SSH into droplet**
```bash
ssh root@your_droplet_ip
```

**3. Install Python & dependencies**
```bash
apt update
apt install python3 python3-pip nginx supervisor
```

**4. Clone/upload project**
```bash
cd /var/www
git clone your-repo visionarc-studio
cd visionarc-studio
pip install -r requirements.txt
```

**5. Configure Gunicorn**
```bash
pip install gunicorn
gunicorn app:app -b 0.0.0.0:5000
```

**6. Setup Nginx reverse proxy**
Create `/etc/nginx/sites-available/visionarc`:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static {
        alias /var/www/visionarc-studio/static;
    }
}
```

Enable site:
```bash
ln -s /etc/nginx/sites-available/visionarc /etc/nginx/sites-enabled/
nginx -t
systemctl restart nginx
```

---

## 🔐 Security Considerations

### Before Production:

1. **Change Debug Mode**
```python
app.run(debug=False)  # IMPORTANT!
```

2. **Set SECRET_KEY**
```python
app.config['SECRET_KEY'] = 'your-secret-key-here'
```

3. **Use Environment Variables**
```python
import os
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key')
```

4. **Enable HTTPS**
- Use Let's Encrypt (free SSL certificates)
- Or buy from certificate authority

5. **Database Security**
- Use strong passwords
- Enable SQL parameterization (SQLAlchemy does this)
- Never commit credentials to Git

6. **Input Validation**
- Already implemented in `/api/contact` and `/api/newsletter`
- Validate all user inputs server-side

7. **CORS Headers**
If needed:
```python
from flask_cors import CORS
CORS(app)
```

8. **Rate Limiting**
```bash
pip install Flask-Limiter
```

```python
from flask_limiter import Limiter
limiter = Limiter(app)

@app.route('/api/contact', methods=['POST'])
@limiter.limit("5 per minute")
def contact():
    # ... implementation
```

---

## 📧 Email Integration

### Current Status
Forms are stored in memory. For production, add email sending.

### Option 1: Flask-Mail + Gmail

```python
from flask_mail import Mail, Message

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('MAIL_USER')
app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASS')

mail = Mail(app)

@app.route('/api/contact', methods=['POST'])
def contact():
    # ... validation code ...
    
    msg = Message(
        subject=f"New message from {data['name']}",
        recipients=['admin@visionarc.com'],
        body=data['message'],
        sender=data['email']
    )
    mail.send(msg)
    
    return jsonify({'success': True}), 200
```

### Option 2: SendGrid

```bash
pip install sendgrid
```

```python
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

sg = SendGridAPIClient(os.environ.get('SENDGRID_API_KEY'))

msg = Mail(
    from_email='hello@visionarc.com',
    to_emails='admin@visionarc.com',
    subject=f"New message from {data['name']}",
    html_content=data['message']
)

response = sg.send(msg)
```

---

## 🗄️ Database Integration

### Current Status
Messages and subscribers stored in memory (lost on app restart).

### Upgrade to SQLAlchemy

```bash
pip install flask-sqlalchemy
```

```python
from flask_sqlalchemy import SQLAlchemy

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///visionarc.db'
db = SQLAlchemy(app)

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    subject = db.Column(db.String(200))
    message = db.Column(db.Text)
    timestamp = db.Column(db.DateTime)

@app.route('/api/contact', methods=['POST'])
def contact():
    # ... validation ...
    msg = Message(
        name=data['name'],
        email=data['email'],
        subject=data['subject'],
        message=data['message'],
        timestamp=datetime.now()
    )
    db.session.add(msg)
    db.session.commit()
    return jsonify({'success': True}), 200
```

---

## 🧪 Testing

### Test the Homepage
```
http://localhost:5000
```

### Test API Endpoints
```powershell
# Test contact form
$body = @{
    name = "Test User"
    email = "test@example.com"
    subject = "Test"
    message = "Test message"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:5000/api/contact" `
  -Method POST `
  -ContentType "application/json" `
  -Body $body

# Test newsletter
$body = @{email = "test@example.com"} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:5000/api/newsletter" `
  -Method POST `
  -ContentType "application/json" `
  -Body $body
```

---

## 🐛 Troubleshooting

### Problem: "Module not found"
```powershell
pip install -r requirements.txt
# Or install individually:
pip install Flask==2.3.3
pip install Werkzeug==2.3.7
pip install Jinja2==3.1.2
```

### Problem: Port 5000 already in use
```powershell
# Find process
Get-NetTCPConnection -LocalPort 5000

# Kill process
Stop-Process -Id <PID> -Force

# Or use different port in app.py
app.run(debug=True, port=8000)
```

### Problem: Template not found
- Check file is in `templates/` directory
- Check filename matches exactly (case-sensitive)
- Restart Flask app

### Problem: Static files not loading
- Check files are in `static/` directory
- Verify paths use `{{ url_for('static', filename='...') }}`
- Clear browser cache (Ctrl+Shift+Delete)

### Problem: Forms not submitting
- Check Flask app is running
- Check browser console for JavaScript errors (F12)
- Check Flask console for error messages
- Verify `/api/contact` and `/api/newsletter` endpoints exist

---

## 📊 Performance Optimization

### Caching
```bash
pip install Flask-Caching
```

```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/portfolio')
@cache.cached(timeout=300)
def portfolio():
    return render_template('portfolio.html')
```

### Compression
```bash
pip install Flask-Compress
```

```python
from flask_compress import Compress
Compress(app)
```

### CDN for Static Files
Configure your CDN (Cloudflare, AWS CloudFront) to serve static files.

---

## 📈 Monitoring & Logging

### Add Logging
```python
import logging
from logging.handlers import RotatingFileHandler

if not app.debug:
    handler = RotatingFileHandler('app.log', maxBytes=10240, backupCount=10)
    handler.setLevel(logging.INFO)
    app.logger.addHandler(handler)
    app.logger.info('VisionArc Studio started')
```

### Monitor with Services
- **New Relic** - Application monitoring
- **Sentry** - Error tracking
- **DataDog** - Infrastructure monitoring
- **LogRocket** - Frontend monitoring

---

## ✨ Next Steps

1. **Setup Database** - Replace in-memory storage
2. **Add Email** - Send confirmations and notifications
3. **User Accounts** - Admin dashboard for managing projects
4. **Blog Admin** - Create and manage blog posts
5. **Image Upload** - Upload portfolio images
6. **Comments** - Enable blog comments
7. **Analytics** - Track website traffic
8. **SEO** - Optimize for search engines

---

## 📞 Support & Resources

- **Flask Documentation**: https://flask.palletsprojects.com/
- **Jinja2 Templates**: https://jinja.palletsprojects.com/
- **SQLAlchemy**: https://www.sqlalchemy.org/
- **Heroku Python**: https://devcenter.heroku.com/articles/getting-started-with-python
- **PythonAnywhere**: https://help.pythonanywhere.com/

---

**Created**: May 15, 2026  
**For**: VisionArc Studio  
**Framework**: Flask 2.3.3 with Jinja2
