from flask import Flask, render_template
import os

app = Flask(__name__)

IMAGE_FOLDER = 'static/images'

@app.route("/")
def gallery():
    images = os.listdir(IMAGE_FOLDER)
    return render_template('index.html', images=images)

if __name__ == '__main__':
    app.run(host ='0.0.0.0', port = 5000)