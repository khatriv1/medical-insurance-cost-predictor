from flask import Flask, render_template, request

from src.pipeline.predict_pipeline import CustomData, PredictPipeline

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/technical')
def technical():
    return render_template('technical.html')


@app.route('/predictdata', methods=['GET', 'POST'])
def predict_datapoint():
    if request.method == 'GET':
        return render_template('home.html')

    data = CustomData(
        age=int(request.form.get('age')),
        sex=request.form.get('sex'),
        bmi=float(request.form.get('bmi')),
        children=int(request.form.get('children')),
        smoker=request.form.get('smoker'),
        region=request.form.get('region')
    )
    results = PredictPipeline().predict(data.get_data_as_data_frame())
    return render_template('home.html', results=results[0])


if __name__ == "__main__":
    app.run(port=5001)
