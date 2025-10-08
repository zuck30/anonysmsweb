# Anonysms Web
Send anonymous SMS messages on web.

![Banner](https://capsule-render.vercel.app/api?type=venom&height=200&color=0:43cea2,100:185a9d&text=AnonysmsWeb&textBg=false&desc=Secure%20anonymous%20messaging%20solution&descAlign=79&fontAlign=50&descAlignY=70&fontColor=f7f5f5)

<p align="center">A Flask based web application for sending anonymous SMS messages, featuring real time validation, responsive design, and integration with the Twilio API.</p>

<h3>Quick Links</h3>

<div align="left">
    <a href="https://github.com/zuck30/anonysmsweb"><img src="https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github" alt="" srcset=""></a>
</div>

<br>
<a href="https://github.com/anonysms"><img align="right" height="auto" width="40%" src="https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExYjh0a3ZkNDB0YjRmeXh6NW5mbXRvbGFocjY3c3V3NnE0cDk1NGlyZSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/mgehTbwxYMnkI/giphy.gif" style="right:0px" /></a>

<ul>
    <li>🔭 Built with <a href="https://www.python.org/">Python</a>, <a href="https://flask.palletsprojects.com/">Flask</a>, <a href="https://html.spec.whatwg.org/">HTML</a>, and <a href="https://www.w3.org/Style/CSS/">CSS</a> for the web interface.</li>
    <li>👨‍💻 Integrates <a href="https://www.twilio.com/">Twilio API</a> for secure SMS delivery.</li>
    <li>📊 Features real-time form validation, character counters, and flash messages for user feedback.</li>
</ul>

<h2> Project Overview</h2>

Anonysmsweb is a web application designed to allow users to send anonymous SMS messages securely. Built with Flask, it offers a modern, responsive interface that works seamlessly across devices. The application includes real-time input validation, live character counting, and clear success/error notifications via flash messages. Integration with the Twilio API ensures reliable message delivery.


<h2> Installation</h2>

1. **Clone the repository**:
   ```
   git clone https://github.com/zuck30/anonysmsweb
   cd anonysmsweb
   ```

2. **Set up a virtual environment** (recommended):
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   - Sign up at [Twilio](https://www.twilio.com/) to get an Account SID, Auth Token, and Twilio phone number.
   - Create a `.env` file in the project root and add your credentials:
     ```env
     SECRET_KEY='a-strong-and-secret-key'
     TWILIO_ACCOUNT_SID='your-account-sid'
     TWILIO_AUTH_TOKEN='your-auth-token'
     TWILIO_PHONE_NUMBER='your-twilio-phone-number'
     ```
   - The application uses `python-dotenv` to load these variables for local development.

5. **Run the Flask app**:
   ```
   python app.py
   ```

## Deploying to Render

This application is ready to deploy on Render.

1.  **Fork this repository** to your GitHub account.
2.  **Create a new "Blueprint"** on Render and connect it to your forked repository.
3.  Render will automatically detect the `render.yaml` file and configure the service.
4.  **Create a secret group** on Render named `twilio-credentials` with your Twilio keys:
    - `TWILIO_ACCOUNT_SID`
    - `TWILIO_AUTH_TOKEN`
    - `TWILIO_PHONE_NUMBER`
5.  **Deploy!** Your application will be live at the URL provided by Render.

<h2>Usage</h2>

- **Launch App**: Run `python app.py` and open the provided URL in a browser (typically `http://localhost:5001`).
- **Send Messages**: Enter the recipient's phone number and message content in the web form. The interface provides real time validation and a character counter.
- **View Feedback**: Receive flash messages indicating success or error after sending a message.
- **Mobile Responsive**: Access the app on phones or tablets with a fully responsive design.

<h2>Web App Features</h2>

| Feature | Description |
|---------|-------------|
| Modern Web Interface | Clean, responsive design that works on all devices |
| Real time Validation | Instant feedback on form inputs (e.g., valid phone number, message length) |
| Character Counter | Live tracking of message length |
| Flash Messages | Clear success/error notifications after sending messages |
| Mobile Responsive | Optimized for phones, tablets, and desktops |



**Languages**

![tools](https://skillicons.dev/icons?i=python,html,css)

**Frameworks & Libraries**

![tools](https://skillicons.dev/icons?i=flask)
<img src="https://img.shields.io/badge/Twilio-F22F46?style=for-the-badge&logo=twilio&logoColor=white" />

**Tools**

![tools](https://skillicons.dev/icons?i=vscode,git,github)


<h2>🤝 Contributing</h2>

Contributions are welcome! Please submit a pull request or open an issue for bug reports, feature requests, or improvements.

<h2>📜 License</h2>

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

<h2>🙏 Acknowledgments</h2>

<div align="center">
<p><strong>Zuck30.</strong></p>
</div>

<h2> TODO::</h2>

- Buy a twilio phone number
- Donation to keep project alive.
