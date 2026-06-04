from flask import Flask, render_template, jsonify
import json

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/estado')
def estado():

    try:

        with open('estado.json', 'r') as archivo:
            datos = json.load(archivo)

        return jsonify(datos)

    except:
        return jsonify({
            "rostro": False,
            "segundos": 0,
            "alerta": False
        })

if __name__ == '__main__':
    app.run(debug=True)