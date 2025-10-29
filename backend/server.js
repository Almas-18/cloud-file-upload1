import express from "express";
import multer from "multer";
import { v2 as cloudinary } from "cloudinary";
import { CloudinaryStorage } from "multer-storage-cloudinary";
import dotenv from "dotenv";

dotenv.config();
const app = express();

cloudinary.config({
  cloud_name: process.env.CLOUDINARY_NAME,
  api_key: process.env.CLOUDINARY_API_KEY,
  api_secret: process.env.CLOUDINARY_API_SECRET,
});

const storage = new CloudinaryStorage({
  cloudinary,
  params: { folder: "uploads", allowed_formats: ["jpg", "png", "pdf"] },
});

const upload = multer({ storage });

app.use(express.static("public"));

app.post("/api/upload", upload.single("file"), (req, res) => {
  res.json({ url: req.file.path });
});

app.listen(5000, () => console.log("Server running on port 5000"));
