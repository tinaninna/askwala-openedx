# Local Open edX Configuration

This directory contains local configuration and credentials.
Real configuration files must never be committed to Git.

## Required files

Create these files locally:

- lms.yml
- cms.yml
- jwt-signing-keys.yml
- studio-oauth-key
- studio-oauth-secret

The YAML files must use the configuration structure expected by
the Open edX Verawood.2 installation.

## Security

- Generate your own JWT signing keys.
- Create your own Studio OAuth application credentials.
- Use your own database and Celery credentials.
- Never copy credentials from another developer.
- Keep all real configuration files out of version control.

The .gitignore file excludes local configuration files.
