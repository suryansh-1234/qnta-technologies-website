# QntaTechnologies Website

The official Flask website for QntaTechnologies, presenting its products,
development projects, company information, and developer resources.

## Features

- Responsive website layout
- Product catalogue with individual product pages
- Separate pages for released resources and planned or developing projects
- Developer and company information
- JSON health endpoint at `/health`
- Separate HTML templates, CSS, and JavaScript assets

## Project structure

```text
qnta_technologies_website/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── products.html
│   ├── product.html
│   ├── released.html
│   ├── planned.html
│   ├── developers.html
│   ├── company.html
│   └── 404.html
└── static/
    ├── style.css
    ├── css/
    │   └── style.css
    └── js/
        └── main.js
```

## Run locally

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

On Termux, run these commands from the project directory.

## Routes

| Path | Purpose |
|---|---|
| `/` | Homepage |
| `/products` | Product catalogue |
| `/products/<slug>` | Individual product details |
| `/released` | Released products and official resources |
| `/planned` | Other projects and planned work |
| `/developers` | Developer information |
| `/company` | Company information |
| `/health` | Deployment health check |

## Production

Install dependencies and run the application with Gunicorn:

```bash
gunicorn --workers 1 --threads 8 --timeout 120 app:app
```

The Flask development server is intended for local development.
Use a production WSGI server for deployment.

## Configuration and safety

- Do not commit secrets, `.env` files, virtual environments, Python caches,
  or backup copies.
- Keep deployment secrets in the hosting provider's environment settings.
- Review changes before committing or publishing the project.
