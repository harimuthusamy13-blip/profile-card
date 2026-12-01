from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/profile", methods=["POST"])
def profile():
    name = request.form.get("name", "").strip()
    bio = request.form.get("bio", "").strip()
    image_url = request.form.get("image_url", "").strip()

    if not name or not bio:
        return render_template("index.html", error="Name and bio are required.")

    profile_data = {
        "name": name,
        "bio": bio,
        "image_url": image_url
    }
    return render_template("profile.html", profile=profile_data)

if __name__ == "__main__":
    app.run(debug=True)