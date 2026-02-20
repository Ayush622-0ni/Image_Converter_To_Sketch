CREATE DATABASE IF NOT EXISTS image_sketch_db;
USE image_sketch_db;

CREATE TABLE images (
    id INT AUTO_INCREMENT PRIMARY KEY,
    original_path VARCHAR(255),
    sketch_path VARCHAR(255),
    upload_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
SELECT*FROM images;
git remote add origin https://github.com/DeepikaGoswami1/Image_Converter_To_Sketch