import os
from flask import Flask, request, jsonify, send_from_directory
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__, static_folder='.')

# Email Configuration from environment variables
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")
RECIPIENT_EMAIL = os.getenv("RECIPIENT_EMAIL", "amaalexport@gmail.com")

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('.', path)

@app.route('/api/inquiry', methods=['POST'])
def handle_inquiry():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No data provided"}), 400
            
        name = data.get("name")
        email = data.get("email")
        interest = data.get("interest")
        message = data.get("message")
        
        if not all([name, email, interest, message]):
            return jsonify({"error": "Missing required fields"}), 400
            
        # Send Email Notification
        if SENDER_EMAIL and SENDER_PASSWORD:
            send_email_notification(name, email, interest, message)
            return jsonify({"success": True, "message": "Inquiry submitted and email sent successfully!"}), 200
        else:
            # If email is not configured, log it and return success for demo purposes
            print(f"--- DEMO MODE: Inquiry Received ---")
            print(f"Name: {name}")
            print(f"Email: {email}")
            print(f"Product of Interest: {interest}")
            print(f"Message: {message}")
            print("-----------------------------------")
            return jsonify({
                "success": True, 
                "message": "Inquiry received in Demo Mode! (SMTP credentials not configured in .env file)"
            }), 200
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500

def send_email_notification(name, client_email, interest, message_text):
    # Create message
    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECIPIENT_EMAIL
    msg['Subject'] = f"New Lead: Inquiry for {interest} from {name}"
    
    body = f"""
    You have received a new business inquiry from your website.
    
    Lead Details:
    --------------------------------------------------
    Name: {name}
    Business Email: {client_email}
    Product of Interest: {interest}
    
    Message:
    {message_text}
    --------------------------------------------------
    
    Amaal Exports Website Backend
    """
    msg.attach(MIMEText(body, 'plain'))
    
    # Connect to server and send
    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls()
    server.login(SENDER_EMAIL, SENDER_PASSWORD)
    server.sendmail(SENDER_EMAIL, RECIPIENT_EMAIL, msg.as_string())
    server.quit()

if __name__ == '__main__':
    # Run on port 8080 to match localhost:8080
    app.run(host='0.0.0.0', port=8080, debug=True)
