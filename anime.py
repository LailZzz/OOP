from flask import Flask
from jikanpy import Jikan

jikan = Jikan()
app = Flask(__name__)


@app.route('/')
def home():
    #
    j = jikan.anime(54595, extension='episodes')
    a = ""
    for episode in j["data"]: 
        a += f"<p>Епізод {episode['mal_id']} з назвою: {episode['title']} має оцінку {episode['score']}</p>"
    return a


@app.route('/season')
def current_season():
    season_data = jikan.seasons(extension='now')
    a = "<h2>Аніме поточного сезону:</h2>"
   
    for anime in season_data['data'][:10]:
        title = anime['title']
        score = anime['score'] if anime['score'] else "Немає оцінки"
        a += f"<p>📺 {title} — ⭐ Оцінка: {score}</p>"
    return a

if __name__ == '__main__':
    app.run(debug=True)