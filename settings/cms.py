from pathlib import Path

"""
Custom CMS settings for local Open edX development.
"""

from cms.envs.production import *  # noqa: F403

# Enable Django's development mode for local testing.
DEBUG = True

# Run Celery tasks immediately during local development.
CELERY_ALWAYS_EAGER = True

# Local LMS and Studio addresses
LMS_BASE = "localhost:18000"
CMS_BASE = "localhost:18010"
LMS_ROOT_URL = "http://localhost:18000"

# Studio OAuth single sign-on
CONFIG_DIR = Path.home() / "openedx-dev" / "config"

SOCIAL_AUTH_EDX_OAUTH2_KEY = (
    CONFIG_DIR / "studio-oauth-key"
).read_text().strip()

SOCIAL_AUTH_EDX_OAUTH2_SECRET = (
    CONFIG_DIR / "studio-oauth-secret"
).read_text().strip()

SOCIAL_AUTH_EDX_OAUTH2_URL_ROOT = "http://localhost:18000"
SOCIAL_AUTH_EDX_OAUTH2_PUBLIC_URL_ROOT = "http://localhost:18000"

# Give Studio a separate login session cookie
SESSION_COOKIE_NAME = "studio_sessionid"

STATIC_URL = "http://localhost:18001/studio/"

COURSE_AUTHORING_MICROFRONTEND_URL = "http://localhost:2001/authoring"

# Allow the local Course Authoring MFE to access Studio.
CORS_ALLOW_CREDENTIALS = True
CORS_ORIGIN_WHITELIST = (
    "http://localhost:2001",
)
CORS_ORIGIN_ALLOW_ALL = False

# Local development: do not trust forwarded HTTPS headers.
SECURE_PROXY_SSL_HEADER = None

# Use HTTP for OAuth callbacks during local development.
SOCIAL_AUTH_REDIRECT_IS_HTTPS = False

# Trust the local Course Authoring MFE for CSRF protection.
CSRF_TRUSTED_ORIGINS = [
    "http://localhost:2001",
]
