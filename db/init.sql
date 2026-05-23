CREATE TABLE IF NOT EXISTS lokasi_kampus (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama_titik VARCHAR(100),
    latitude DOUBLE,
    longitude DOUBLE,
    radius_meter INT
);

CREATE TABLE IF NOT EXISTS mahasiswa (
    nim VARCHAR(15) PRIMARY KEY,
    nama VARCHAR(100),
    password VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS absensi (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nim VARCHAR(15),
    waktu_absen TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    latitude DOUBLE,
    longitude DOUBLE,
    status VARCHAR(20),
    FOREIGN KEY (nim) REFERENCES mahasiswa(nim)
);

-- Data Dummy Kampus Utama Esa Unggul (Titik Tengah Koordinat Kebon Jeruk)
INSERT INTO lokasi_kampus (nama_titik, latitude, longitude, radius_meter) 
VALUES ('Kampus Utama', -6.2256, 106.8456, 100);

-- Data Dummy Mahasiswa
INSERT INTO mahasiswa (nim, nama, password) 
VALUES ('20230801001', 'Budi Santoso', 'password123');