from flask import Flask, session, render_template, redirect, url_for

app = Flask(__name__)
app.secret_key = "secret123"

@app.route("/")
def profile():
    user = session.get("user")
    if not user:
        return redirect("http://localhost/auth/login")
    return render_template("profile.html", user=user)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5012)
