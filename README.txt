
Cloud File Upload - Ready to Deploy
==================================

What is included:
- frontend/ (index.html + style.css) : simple upload form for Vercel deployment
- backend/ (app.py) : Flask backend that uploads files to S3
- requirements.txt : Python dependencies

Default placeholders:
- AWS region set to: ap-south-1 (Mumbai)
- S3 bucket name placeholder: almas-cloud-upload-2025
- AWS credentials placeholders are in backend/app.py - replace with your Access Key and Secret Key
  OR, better: configure an IAM role for the server (if using EC2/Render) and remove keys from code.

Quick setup (local):
1. Create an S3 bucket named 'almas-cloud-upload-2025' or change BUCKET_NAME in backend/app.py.
2. Create an IAM user with AmazonS3FullAccess and get Access Key & Secret Key.
3. Install dependencies and run backend:
   pip install -r requirements.txt
   python backend/app.py
4. Open frontend/index.html in browser and update BACKEND_URL in the script to http://localhost:5000/upload

Deploy backend to Render (recommended free):
- Create a new Web Service on Render, link GitHub repo or upload files, set python startup command:
  gunicorn app:app --bind 0.0.0.0:$PORT
- Set environment variables on Render: AWS_ACCESS_KEY, AWS_SECRET_KEY, BUCKET_NAME, AWS_REGION (recommended over hardcoding)

Deploy frontend to Vercel:
- Create a new project on Vercel from your frontend folder repo
- After deploy, update the BACKEND_URL in frontend/index.html to your Render service URL + /upload

Security note:
- Do NOT commit real AWS keys to GitHub. Use environment variables in hosting provider.
- For EC2, prefer using IAM Role attached to instance instead of keys.

Good luck for your drive!
