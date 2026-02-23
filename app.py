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

    return (
        f"App: {appname}\n"
        f"Environment: {env}\n"
        f"Owner: {owner}\n"
        f"Pod Hostname: {hostname}"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)