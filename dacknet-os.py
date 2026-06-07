from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    print("=" * 50)
    print("  DackNet-Ops — Starting server...")
    print("  Open: http://localhost:8080")
    print("  Password: dacknet@4631")
    print("=" * 50)
    app.run(host="0.0.0.0", port=8080, debug=False)
