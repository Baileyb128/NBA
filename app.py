from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/search", methods=["GET", "POST"])
def search_team():
    error_message = None

    if request.method == "POST":
        query = request.form.get("query", "").strip()

        if len(query) < 3:
            error_message = "Please enter at least 3 characters before searching again."
        else:
            # Sprint 1: results page is not implemented yet.
            pass

    return render_template("search.html", error_message=error_message)


if __name__ == "__main__":
    app.run(debug=True)