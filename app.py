from flask import Flask, render_template

app = Flask(__name__)

# Sample artwork data
artworks = [
    {
        "title": "Starry Night",
        "artist": "Vincent van Gogh",
        "image": "https://images.unsplash.com/photo-1579783902614-a3fb3927b6a5?w=600"
    },
    {
        "title": "Modern Abstract",
        "artist": "Emma Johnson",
        "image": "https://images.unsplash.com/photo-1578301978018-3005759f48f7?w=600"
    },
    {
        "title": "Nature Beauty",
        "artist": "David Smith",
        "image": "https://images.unsplash.com/photo-1579783901586-d88db74b4fe4?w=600"
    }
]

@app.route("/")
def home():
    return render_template("index.html", artworks=artworks)

if __name__ == "__main__":
    app.run(debug=True)