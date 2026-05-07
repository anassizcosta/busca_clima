import os
from flask import Flask, render_template, request
from dotenv import load_dotenv


from weather_service import buscar_clima_por_cidade


load_dotenv()

app = Flask(__name__)


@app.route('/', methods=['GET'])
def home():

    cidade = request.args.get('cidade', '').strip()

    weather = None
    error = None

    if cidade:

        result = buscar_clima_por_cidade(cidade)


        if result.get("erro"):
            error = result.get("message")
        else:
            weather = result.get("data")

    return render_template("index.html", weather=weather, error=error, cidade=cidade)


if __name__ == '__main__':

    app.run(debug=True)



