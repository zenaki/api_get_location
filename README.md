# Get Location API

FastAPI endpoint yang digunakan untuk mendapatkan latitude dan longitude berdasarkan IP address publik Anda.

## Fitur

- Mendeteksi lokasi geografis (latitude, longitude) dari IP address
- Mendapatkan informasi tambahan seperti kota dan negara
- Menggunakan multiple API services dengan fallback mechanism:
  - ip-api.com
  - ipinfo.io
  - ipwhois.app

## Instalasi

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Cara Menjalankan

Jalankan server dengan perintah:
```bash
python main.py
```

Server akan berjalan di `http://localhost:8000`

## Cara Menggunakan

Buka browser atau gunakan curl/http client untuk mengakses:
```
http://localhost:8000
```

## Response Format

Contoh response JSON:
```json
{
  "latitude": -6.2088,
  "longitude": 106.8456,
  "city": "Jakarta",
  "country": "Indonesia",
  "ip": "36.72.x.x"
}
```

## Dependencies

- FastAPI - Web framework
- uvicorn - ASGI server
- httpx - HTTP client untuk request ke eksternal API

## Catatan

- API ini mendeteksi IP address publik Anda, bukan IP localhost (127.0.0.1)
- Pastikan Anda memiliki koneksi internet saat menggunakan API ini
- Jika satu API gagal, sistem akan otomatis mencoba API lainnya
