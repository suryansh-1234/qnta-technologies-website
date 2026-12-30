from flask import Flask, render_template, abort

app = Flask(__name__)

PRODUCTS = [
    {"slug":"qntaai","name":"QntaAI","category":"AI & Research",
     "status":"Available",
     "description":"An AI assistant with multi-model chat, web search, citations, and file analysis.",
     "url":"https://qntaai.onrender.com"},
    {"slug":"qntalm","name":"QntaLM","category":"AI & Research",
     "status":"Release",
     "description":"An offline-first AI experience for Android, powered by local inference through llama.cpp.",
     "url":"https://suryansh-1234.github.io/QntaLM-Website/",
     "download_url":"https://github.com/suryansh-1234/QntaLM-Website/releases/download/v1.0/QntaLM-v1.0.apk"},
    {"slug":"qntaai-code","name":"QntaAI-Code","category":"AI & Research",
     "status":"In development",
     "description":"An AI coding project within the Qnta ecosystem.",
     "url":None},
    {"slug":"qntabrowser","name":"QntaBrowser","category":"Platforms",
     "status":"In development",
     "description":"An Android browser project focused on the browsing experience and essential browser features.",
     "url":None},
    {"slug":"qntaos","name":"QntaOS","category":"Platforms",
     "status":"Prototype",
     "description":"An operating-system project with a separate native Qt/QML prototype and supporting system API.",
     "url":None},
    {"slug":"qntasite","name":"QntaSite","category":"Platforms",
     "status":"Available",
     "description":"A Qnta website project for creating and managing web experiences.",
     "url":"https://qntasite.onrender.com"},
    {"slug":"qntaauth","name":"QntaAuth","category":"Developer Tools",
     "status":"In development",
     "description":"An authentication and team-access project for the Qnta ecosystem.",
     "url":None},
    {"slug":"qntaapi","name":"QntaAPI","category":"Developer Tools",
     "status":"Planned",
     "description":"A planned developer API platform for accessing Qnta capabilities programmatically.",
     "url":None},
    {"slug":"qntadashboard","name":"QntaDashboard","category":"Developer Tools",
     "status":"Project",
     "description":"A dashboard project for monitoring Qnta services and ecosystem status.",
     "url":None},
    {"slug":"qntadocs","name":"QntaDocs","category":"Company Resources",
     "status":"Available",
     "description":"The official documentation for QntaAI and the wider Qnta ecosystem.",
     "url":"https://qntadocs.onrender.com"},
    {"slug":"qntainfrastructure","name":"QntaInfrastructure","category":"Company Resources",
     "status":"Available",
     "description":"Documentation covering Qnta infrastructure and technical architecture.",
     "url":"https://suryansh-1234.github.io"},
    {"slug":"qntapresentation","name":"QntaPresentation","category":"Company Resources",
     "status":"Official resource",
     "description":"The official QntaTechnologies company presentation.",
     "url":None},
]

CATEGORIES = ["AI & Research", "Platforms", "Developer Tools", "Company Resources"]

@app.context_processor
def inject_globals():
    return {"categories": CATEGORIES}

@app.route("/health")
def check():
	return "OK",200

@app.route("/")
def home():
    return render_template("index.html", title="Home", products=PRODUCTS)

@app.route("/products")
def products():
    return render_template("products.html", title="Products", products=PRODUCTS)


@app.route("/released")
def released():
    released_products = [
        p for p in PRODUCTS
        if p["status"] in ("Available", "Official resource", "Release")
    ]
    return render_template(
        "released.html",
        title="Released",
        products=released_products,
    )


@app.route("/planned")
def planned():
    planned_products = [
        p for p in PRODUCTS
        if p["status"] not in ("Available", "Official resource", "Release")
    ]
    return render_template(
        "planned.html",
        title="Planned",
        products=planned_products,
    )

@app.route("/products/<slug>")
def product_detail(slug):
    product = next((p for p in PRODUCTS if p["slug"] == slug), None)
    if product is None:
        abort(404)
    return render_template("product.html", title=product["name"], product=product)

@app.route("/developers")
def developers():
    return render_template("developers.html", title="Developers")

@app.route("/company")
def company():
    return render_template("company.html", title="Company")

@app.route("/health")
def health():
    return {"status": "ok"}

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html", title="Page not found"), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
