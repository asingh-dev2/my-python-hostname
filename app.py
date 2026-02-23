from flask import Flask
import socket
import os

app = Flask(__name__)

@app.route("/")
def hello():
    hostname = socket.gethostname()
    env = os.getenv("ENV", "not-set")
    appname = os.getenv("APPNAME", "unknown-app")
    owner = os.getenv("OWNER", "unknown-owner")

    return f"""
    <html>
    <head>
        <title>Hostname App</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; }}
            h2 {{ color: #2c3e50; }}
            ul {{ line-height: 1.8; }}
        </style>
    </head>
    <body>
        <h2>Hostname Application Details</h2>
        <ul>
            <li><b>App:</b> {appname}</li>
            <li><b>Environment:</b> {env}</li>
            <li><b>Owner:</b> {owner}</li>
            <li><b>Pod Hostname:</b> {hostname}</li>
        </ul>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)