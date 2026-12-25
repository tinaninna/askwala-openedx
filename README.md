# Askwala — Customized Open edX Demonstration

**Learn. Grow. Move Forward.**

Askwala is a customized Open edX learning platform demonstration based on the Verawood release.

## Brand

- Audience: Employees and external learners
- Style: Modern, friendly, accessible
- Colors: Teal, green, and white
- Logo concept: Book and growth symbol

## Technology

- Open edX Verawood.2
- Python 3.12 and Django
- React and JavaScript
- MySQL 8
- MongoDB 7
- Redis and Memcached

## Project structure

- `openedx-platform/` — Open edX platform source
- `mfe/` — Frontend applications
- `settings/` — Custom LMS and CMS settings
- `themes/askwala/` — Askwala theme
- `config/` — Local configuration documentation and examples
- `bin/` — Local development launcher

## Local development

This setup uses Windows 11, WSL2, Ubuntu 24.04 and Ubuntu 22.04 for MongoDB. Docker is not used.

## Local services

- LMS: http://localhost:18000
- Studio: http://localhost:18010
- Authoring: http://localhost:2001/authoring/home
- Learning: http://localhost:2000/learning/
- Learner Dashboard: http://localhost:1996/learner-dashboard/

## Security

Local credentials, JWT signing keys, OAuth secrets, database configuration, and learner data must never be committed.

See `config/README.md` for configuration guidance.

## Source code

Open edX and frontend repositories are included as Git submodules pinned to specific commits.

## Project status

This is an ongoing customization and demonstration project. Further work includes improving Askwala branding, theming, and the learner experience.
