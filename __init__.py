from flask import Flask
from flask_talisman import Talisman

app = Flask(__name__)

# Configure Talisman security headers
talisman = Talisman(
    app,
    content_security_policy={
        "default-src": "'self'",
    },
    force_https=True,
)
