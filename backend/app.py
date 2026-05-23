import os
import math
from flask import Flask, request, jsonify, render_template
import pymysql

app = Flask(__name__)

# Helper untuk koneksi database ke container MySQL
def get_db_connection():
    return pymysql.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER', 'user_presensi'),
        password=os.environ.get('DB_PASSWORD', 'password_presensi'),
        database=os.environ.get('DB_NAME', 'db_presensi'),
        cursorclass=pymysql.cursors.DictCursor
    )

# Fungsi Haversine untuk menghitung jarak antara dua koordinat GPS (dalam meter)
def hitung_jarak(lat1, lon1, lat2, lon2):
    R = 6371000  # Jari-jari bumi dalam satuan meter
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)

    a = math.sin(delta_phi / 2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

# 1. Rute Utama UI Web Testing Panel
@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

# 2. Endpoint API Login (UC6)
@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    nim = data.get('nim')
    password = data.get('password')

    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM mahasiswa WHERE nim = %s AND password = %s", (nim, password))
            user = cursor.fetchone()
            if user:
                return jsonify({"status": "success", "message": "Login Berhasil", "nama": user['nama']}), 200
            else:
                return jsonify({"status": "error", "message": "NIM atau Password salah"}), 401
    finally:
        conn.close()

# 3. Endpoint API Kirim Absensi + Validasi Radius (UC7 & UC8)
@app.route('/api/absensi', methods=['POST'])
def absen():
    data = request.json
    nim = data.get('nim')
    mhs_lat = float(data.get('latitude'))
    mhs_lon = float(data.get('longitude'))

    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # Ambil data radius dan titik pusat kampus
            cursor.execute("SELECT * FROM lokasi_kampus LIMIT 1")
            kampus = cursor.fetchone()
            
            if not kampus:
                return jsonify({"status": "error", "message": "Data lokasi kampus belum diatur"}), 500

            # Hitung jarak mahasiswa ke kampus menggunakan rumus Haversine
            jarak = hitung_jarak(mhs_lat, mhs_lon, kampus['latitude'], kampus['longitude'])
            
            if jarak <= kampus['radius_meter']:
                status_absen = "Hadir"
                # Simpan log kehadiran mahasiswa ke db
                cursor.execute(
                    "INSERT INTO absensi (nim, latitude, longitude, status) VALUES (%s, %s, %s, %s)",
                    (nim, mhs_lat, mhs_lon, status_absen)
                )
                conn.commit()
                return jsonify({
                    "status": "success", 
                    "message": f"Absensi berhasil! Jarak Anda {round(jarak, 2)} meter dari kampus.",
                    "data_status": status_absen
                }), 200
            else:
                return jsonify({
                    "status": "error", 
                    "message": f"Anda berada di luar radius kampus! Jarak: {round(jarak, 2)} meter."
                }), 400
    finally:
        conn.close()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)