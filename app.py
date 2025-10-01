import os
from flask import Flask, render_template, request, flash, redirect, url_for
from twilio.rest import Client
from twilio.base.exceptions import TwilioRestException
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'your-secret-key-here')

# Twilio configuration
TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_PHONE_NUMBER = os.getenv('TWILIO_PHONE_NUMBER')

def validate_twilio_credentials():
    """Validate that all required Twilio credentials are set"""
    missing_vars = []
    for var, value in [
        ('TWILIO_ACCOUNT_SID', TWILIO_ACCOUNT_SID),
        ('TWILIO_AUTH_TOKEN', TWILIO_AUTH_TOKEN),
        ('TWILIO_PHONE_NUMBER', TWILIO_PHONE_NUMBER)
    ]:
        if not value:
            missing_vars.append(var)
    
    if missing_vars:
        raise ValueError(f"Missing environment variables: {', '.join(missing_vars)}")

@app.route('/')
def index():
    """Home page with project information"""
    return render_template('index.html')

@app.route('/send-sms', methods=['GET', 'POST'])
def send_sms():
    """Send SMS page with form"""
    if request.method == 'POST':
        try:
            # Validate Twilio credentials first
            validate_twilio_credentials()
            
            # Get form data
            country_code = request.form.get('country_code', '').strip()
            phone_number = request.form.get('phone_number', '').strip()
            message = request.form.get('message', '').strip()
            
            # Validate inputs
            errors = []
            
            if not country_code:
                errors.append("Country code is required")
            elif not country_code.startswith('+'):
                errors.append("Country code must start with '+'")
            elif not country_code[1:].isdigit():
                errors.append("Country code must contain only digits after '+'")
            
            if not phone_number:
                errors.append("Phone number is required")
            elif not phone_number.isdigit():
                errors.append("Phone number must contain only digits")
            elif len(phone_number) < 3 or len(phone_number) > 15:
                errors.append("Phone number must be between 3-15 digits")
            
            if not message:
                errors.append("Message is required")
            elif len(message) > 1600:  # Twilio's maximum message length
                errors.append("Message is too long (maximum 1600 characters)")
            
            if errors:
                for error in errors:
                    flash(error, 'error')
                return render_template('send_sms.html', 
                                    country_code=country_code,
                                    phone_number=phone_number,
                                    message=message)
            
            # Combine country code and phone number
            to_number = country_code + phone_number
            
            # Initialize Twilio client and send SMS
            client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
            message_obj = client.messages.create(
                body=message,
                from_=TWILIO_PHONE_NUMBER,
                to=to_number
            )
            
            # Success - show result page
            return render_template('result.html', 
                                success=True,
                                sid=message_obj.sid,
                                to_number=to_number,
                                message=message)
            
        except ValueError as ve:
            flash(f"Configuration error: {str(ve)}", 'error')
        except TwilioRestException as te:
            flash(f"Twilio error: {str(te)}", 'error')
        except Exception as e:
            flash(f"Unexpected error: {str(ve)}", 'error')
        
        return render_template('send_sms.html',
                            country_code=request.form.get('country_code', ''),
                            phone_number=request.form.get('phone_number', ''),
                            message=request.form.get('message', ''))
    
    # GET request - show empty form
    return render_template('send_sms.html')

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')

if __name__ == '__main__':
    # Check if Twilio credentials are set
    try:
        validate_twilio_credentials()
        print("Twilio credentials validated successfully!")
    except ValueError as e:
        print(f"Warning: {str(e)}")
    
    app.run(debug=True, host='0.0.0.0', port=5001)