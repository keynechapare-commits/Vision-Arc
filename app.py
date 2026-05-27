from flask import Flask, render_template, request, jsonify
import json
from datetime import datetime

app = Flask(__name__)

# Store messages in memory (in production, use a database)
messages = []
newsletter_subscribers = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/portfolio')
def portfolio():
    return render_template('portfolio.html')

@app.route('/blog')
def blog():
    return render_template('blog.html')

# API Routes for Form Submissions
@app.route('/api/contact', methods=['POST'])
def contact():
    """Handle contact form submissions"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not all(key in data for key in ['name', 'email', 'subject', 'message']):
            return jsonify({'success': False, 'error': 'Missing required fields'}), 400
        
        # Store message
        message = {
            'id': len(messages) + 1,
            'name': data['name'],
            'email': data['email'],
            'subject': data['subject'],
            'message': data['message'],
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        messages.append(message)
        
        # In production, send email here
        print(f"New message from {data['name']}: {data['subject']}")
        
        return jsonify({
            'success': True,
            'message': 'Thank you! Your message has been sent successfully.',
            'data': message
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/newsletter', methods=['POST'])
def newsletter():
    """Handle newsletter subscription"""
    try:
        data = request.get_json()
        email = data.get('email')
        
        if not email:
            return jsonify({'success': False, 'error': 'Email is required'}), 400
        
        # Check if already subscribed
        if email in newsletter_subscribers:
            return jsonify({
                'success': False,
                'error': 'This email is already subscribed'
            }), 400
        
        # Add subscriber
        newsletter_subscribers.append(email)
        
        # In production, integrate with email service (Mailchimp, SendGrid, etc.)
        print(f"New newsletter subscriber: {email}")
        
        return jsonify({
            'success': True,
            'message': 'Successfully subscribed! Check your email for confirmation.'
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/messages', methods=['GET'])
def get_messages():
    """Get all contact messages (for admin dashboard)"""
    return jsonify({'messages': messages}), 200

@app.route('/api/subscribers', methods=['GET'])
def get_subscribers():
    """Get all newsletter subscribers (for admin dashboard)"""
    return jsonify({'subscribers': newsletter_subscribers, 'count': len(newsletter_subscribers)}), 200

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(error):
    return render_template('500.html'), 500

if __name__ == '__main__':
    # For development
    app.run(debug=True, host='0.0.0.0', port=5000)
    
    # For production, use: gunicorn app:app
