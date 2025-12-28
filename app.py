from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# ------------------ BASE TEMPLATE ------------------
BASE_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>ARCHZONE DESIGNERS & DEVELOPERS</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <style>
        :root {
            --navy-dark: #0E1A2B;
            --navy-light: #111C2E;
            --gold: #D4AF37;
            --gold-soft: #E3C77A;
            --white: #ffffff;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: "Segoe UI", Arial, sans-serif;
        }

        body {
            background: linear-gradient(to bottom, var(--navy-dark), var(--navy-light));
            color: var(--white);
        }

        header {
            padding: 20px 8%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid rgba(255,255,255,0.1);
        }

        header h2 {
            font-size: 18px;
            letter-spacing: 1px;
        }

        nav a {
            color: var(--white);
            margin-left: 20px;
            text-decoration: none;
            font-size: 14px;
        }

        .btn-gold {
            background: var(--gold);
            color: #000;
            padding: 8px 18px;
            border-radius: 25px;
            font-weight: bold;
        }

        section {
            padding: 80px 8%;
        }

        .hero {
            height: 80vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
            text-align: center;
        }

        .hero h1 span {
            color: var(--gold);
        }

        .services {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 30px;
            margin-top: 40px;
        }

        .card {
            padding: 30px;
            background: rgba(255,255,255,0.05);
            border-radius: 15px;
            border: 1px solid rgba(255,255,255,0.1);
            text-align: center;
        }

        form {
            max-width: 450px;
            margin-top: 30px;
        }

        input, textarea {
            width: 100%;
            padding: 12px;
            margin-bottom: 15px;
            border-radius: 8px;
            border: none;
        }

        footer {
            text-align: center;
            padding: 20px;
            font-size: 13px;
            opacity: 0.7;
        }
    </style>
</head>

<body>

<header>
    <h2>ARCHZONE DESIGNERS & DEVELOPERS</h2>
    <nav>
        <a href="/">Home</a>
        <a href="/about">About</a>
        <a href="/services">Services</a>
        <a href="/projects">Projects</a>
        <a href="/contact" class="btn-gold">Contact</a>
    </nav>
</header>

{{ content }}

<footer>
    © 2025 ARCHZONE DESIGNERS & DEVELOPERS. All Rights Reserved.
</footer>

</body>
</html>
"""

# ------------------ ROUTES ------------------

@app.route("/")
def home():
    content = """
    <section class="hero">
        <h1>Designing Spaces.<br><span>Defining Lifestyle.</span></h1>
        <p>Premium architectural design & development solutions.</p>
    </section>
    """
    return render_template_string(BASE_HTML, content=content)

@app.route("/about")
def about():
    content = """
    <section>
        <h2>About Us</h2>
        <p>
        ARCHZONE DESIGNERS & DEVELOPERS is a creative studio delivering
        architecture, interior, and planning solutions with a premium mindset.
        </p>
    </section>
    """
    return render_template_string(BASE_HTML, content=content)

@app.route("/services")
def services():
    content = """
    <section>
        <h2>Our Services</h2>
        <div class="services">
            <div class="card">Architecture Design</div>
            <div class="card">Interior Design</div>
            <div class="card">Planning & Approvals</div>
            <div class="card">Design + Execution</div>
        </div>
    </section>
    """
    return render_template_string(BASE_HTML, content=content)

@app.route("/projects")
def projects():
    content = """
    <section>
        <h2>Our Projects</h2>
        <p>Selected works showcasing our design philosophy.</p>
    </section>
    """
    return render_template_string(BASE_HTML, content=content)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")

        print("New enquiry:", name, email, message)
        return redirect(url_for("contact"))

    content = """
    <section>
        <h2>Contact Us</h2>
        <form method="POST">
            <input type="text" name="name" placeholder="Your Name" required>
            <input type="email" name="email" placeholder="Your Email" required>
            <textarea name="message" placeholder="Your Message" required></textarea>
            <button class="btn-gold" type="submit">Send Enquiry</button>
        </form>
    </section>
    """
    return render_template_string(BASE_HTML, content=content)

# ------------------ RUN ------------------
if __name__ == "__main__":
    app.run(debug=True)
