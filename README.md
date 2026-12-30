# QntaTechnologies

<p align="center">
  <strong>Where Curiosity &gt; Age begins.</strong>
</p>

<p align="center">
  Building technology, exploring ideas, and turning curiosity into useful products.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Organization-QntaTechnologies-18181B?style=for-the-badge" alt="QntaTechnologies">
  <img src="https://img.shields.io/badge/Backend-Flask-black?style=for-the-badge&logo=flask" alt="Flask">
  <img src="https://img.shields.io/badge/Language-Python-blue?style=for-the-badge&logo=python" alt="Python">
</p>

---

## About

**QntaTechnologies** is an independent technology organization focused on software development, computer science, research, and building useful technology products.

This repository contains the source code for the official QntaTechnologies website, providing information about the organization, its products, projects, and developer resources.

## Product Ecosystem

### AI & Research

- **QntaAI** — AI assistant and multi-model experience.
- **QntaLM** — Offline-first AI experience powered by local inference.
- **QntaAI-Code** — AI coding project.

### Platforms

- **QntaBrowser** — Android browser project.
- **QntaOS** — Operating-system research and development.
- **QntaSite** — Website creation and management platform.

### Developer Tools

- **QntaAuth** — Authentication and access management.
- **QntaAPI** — Developer API platform.
- **QntaDashboard** — Project and service monitoring.

### Company Resources

- **QntaDocs** — Qnta documentation.
- **QntaInfrastructure** — Technical architecture documentation.
- **QntaPresentation** — Official organization presentation.

*Product availability and development status are maintained in the website catalogue.*

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML | Page structure |
| CSS | Styling and responsive layouts |
| JavaScript | Client-side functionality |
| Jinja2 | Server-side templates |
| Gunicorn | Production WSGI server |

## Project Structure

    qnta-technologies-website/
    ├── app.py
    ├── requirements.txt
    ├── README.md
    ├── .gitignore
    ├── static/
    │   └── style.css
    └── templates/
        ├── base.html
        ├── index.html
        ├── products.html
        ├── product.html
        ├── released.html
        ├── planned.html
        ├── developers.html
        ├── company.html
        └── 404.html

## Getting Started

### Requirements

- Python 3.10 or newer
- pip
- Git

### 1. Clone the repository

    git clone https://github.com/suryansh-1234/qnta-technologies-website.git
    cd qnta-technologies-website

### 2. Install dependencies

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

### 3. Run the application

    python app.py

Open http://127.0.0.1:5000 in your browser.

### Termux

The application can also be developed and run in Termux on Android using the same Python commands.

## Application Routes

| Route | Description |
|---|---|
| `/` | Organization homepage |
| `/products` | Complete product catalogue |
| `/products/<slug>` | Individual product details |
| `/released` | Released products and resources |
| `/planned` | Planned and developing projects |
| `/developers` | Developer information |
| `/company` | Organization information |
| `/health` | Application health endpoint |

## Production Deployment

Use Gunicorn for production instead of Flask's development server.

    gunicorn --workers 1 --threads 8 --timeout 120 app:app

Configure the hosting provider to install dependencies and execute this command.

Keep deployment secrets and environment-specific configuration outside the repository.

## Development Principles

- Build useful products.
- Prioritize functionality, reliability, and maintainability.
- Maintain understandable architecture.
- Document meaningful changes.
- Represent product availability accurately.
- Protect credentials and private configuration.

## Contributing

Ideas, feedback, and constructive contributions are welcome.

1. Understand the existing application structure.
2. Keep changes focused and maintainable.
3. Test affected routes and functionality.
4. Document important changes.

## Organization

**QntaTechnologies**

*Where Curiosity > Age begins.*

---

<p align="center">
  <strong>Built with curiosity. Developed with purpose.</strong>
</p>
