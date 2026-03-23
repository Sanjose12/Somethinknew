from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    memories = [
        {
            "image": "kolase1.png",
            "title": "Our Little Story",
            "subtitle": "Potongan kecil dari semua momen yang bikin semuanya terasa hangat."
        },
        {
            "image": "kolase2.png",
            "title": "My Favorite Person",
            "subtitle": "Semua hal sederhana terasa lebih indah karena ada kamu di dalamnya."
        }
    ]

    return render_template(
        "index.html",
        memories=memories,
        song_file="lagu.mp3",
        song_label="Our Song",
        video_file="video_kita.mp4"
    )

if __name__ == '__main__':
    app.run(debug=True)