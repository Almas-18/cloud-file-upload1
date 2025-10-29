
from flask import Flask, request, jsonify
import boto3
from botocore.exceptions import NoCredentialsError, ClientError
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# AWS configuration - replace the placeholders with your AWS credentials or use IAM role
AWS_ACCESS_KEY = "REPLACE_WITH_YOUR_ACCESS_KEY"
AWS_SECRET_KEY = "REPLACE_WITH_YOUR_SECRET_KEY"
AWS_REGION = "ap-south-1"
BUCKET_NAME = "almas-cloud-upload-2025"

s3 = boto3.client(
    's3',
    aws_access_key_id=AWS_ACCESS_KEY,
    aws_secret_access_key=AWS_SECRET_KEY,
    region_name=AWS_REGION
)

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    try:
        s3.upload_fileobj(file, BUCKET_NAME, file.filename)
        return jsonify({"message": f"Uploaded {file.filename} to S3 bucket {BUCKET_NAME}"}), 200
    except NoCredentialsError:
        return jsonify({"error": "AWS credentials not provided or invalid"}), 403
    except ClientError as e:
        return jsonify({"error": str(e)}), 500

@app.route('/ping', methods=['GET'])
def ping():
    return jsonify({"status": "ok"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
