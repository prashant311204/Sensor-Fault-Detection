
from flask import Flask, render_template, jsonify, request, send_file

from src.exception import CustomException
from src.logger import logging as lg
import os
import sys
import yaml

from src.pipeline.training_pipeline import TrainingPipeline
from src.pipeline.prediction_pipeline import PredictionPipeline


app = Flask(__name__)


# Home Route
@app.route("/")
def home():
    return render_template("index.html")


# Training Route
@app.route("/train")
def train_route():
    try:
        lg.info("Training pipeline started.")

        train_pipeline = TrainingPipeline()
        train_pipeline.run_pipeline()

        lg.info("Training completed successfully.")

        return "Training Completed."

    except Exception as e:
        lg.exception("Error occurred during model training.")
        raise CustomException(e, sys)


# Prediction Route
@app.route('/predict', methods=['POST', 'GET'])
def upload():

    try:

        if request.method == 'POST':

            # Create Prediction Pipeline Object
            prediction_pipeline = PredictionPipeline(request)

            # Run Prediction Pipeline
            prediction_file_detail = prediction_pipeline.run_pipeline()

            lg.info("Prediction completed. Downloading prediction file.")

            return send_file(
                prediction_file_detail.prediction_file_path,
                download_name=prediction_file_detail.prediction_file_name,
                as_attachment=True
            )

        else:
            return render_template('upload_file.html')

    except Exception as e:
        lg.exception("Error occurred during prediction.")
        return render_template(
            "upload_file.html",
            error_message=(
                "We couldn't process that file. Upload a readable CSV with "
                "the 590 sensor columns used by this model."
            ),
        ), 400


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "5000")),
        debug=False,
    )
