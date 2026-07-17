from flask import Flask, render_template, request, jsonify
from database import create_table
from scraper import scrape_website

app = Flask(__name__)

create_table()

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/scrape", methods=["POST"])
def scrape():

    data = request.get_json()

    url = data["url"]

    hasil = scrape_website(url)

    return jsonify(hasil)


if __name__ == "__main__":
    app.run(debug=True)