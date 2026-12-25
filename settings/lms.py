import sys

"""
Custom LMS settings for local Open edX development.
"""

from lms.envs.production import *  # noqa: F403

# Enable Django's development mode for local testing.
DEBUG = True

# Run Celery tasks immediately during local development.
CELERY_ALWAYS_EAGER = True

# Log out of Studio when logging out of the LMS
IDA_LOGOUT_URI_LIST = [
    "http://localhost:18010/logout/",
]

STATIC_URL = "http://localhost:18001/"

# Load the local JWT signing keys.
from pathlib import Path
import yaml

CONFIG_DIR = Path.home() / "openedx-dev" / "config"

JWT_KEY_CONFIG = CONFIG_DIR / "jwt-signing-keys.yml"

JWT_AUTH.update(
    yaml.safe_load(JWT_KEY_CONFIG.read_text())["JWT_AUTH"]
)

SESSION_COOKIE_SAMESITE = "Lax"

# Allow the local Course Authoring MFE to access the LMS.
CORS_ALLOW_CREDENTIALS = True
CORS_ORIGIN_WHITELIST = (
    "http://localhost:2001",  # Course Authoring
    "http://localhost:2000",  # Learning
    "http://localhost:1996",  # Learner Dashboard
)
CORS_ORIGIN_ALLOW_ALL = False

ENABLE_MFE_CONFIG_API = True

# Store course files in a local directory owned by the current user.
MODULESTORE = {
    **MODULESTORE,
    "default": {
        **MODULESTORE["default"],
        "OPTIONS": {
            **MODULESTORE["default"]["OPTIONS"],
            "stores": [
                {
                    **store,
                    "OPTIONS": {
                        **store["OPTIONS"],
                        "fs_root": Path.home() / "openedx-dev/data/modulestore",
                    },
                }
                for store in MODULESTORE["default"]["OPTIONS"]["stores"]
            ],
        },
    },
}

# --------------------------------------------------
# Askwala custom theme
# --------------------------------------------------

from openedx.envs.common import make_mako_template_dirs

ENABLE_COMPREHENSIVE_THEMING = True

COMPREHENSIVE_THEME_DIRS = [
    str(Path.home() / "openedx-dev/themes"),
]

TEMPLATES[1]["DIRS"] = make_mako_template_dirs(sys.modules[__name__])

DEFAULT_SITE_THEME = "askwala"