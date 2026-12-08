# Tugas Praktikum Pertemuan 7 - REST API Katalog (Category & Product)

## Identitas Praktikan
- **Nama:** Ilyas Ramadhan
- **NIM:** 123140016
- **Kelas:** RB
- **Mata Kuliah:** Pengembangan Aplikasi Web - Institut Teknologi Sumatera (ITERA)

## Deskripsi Relasi 2 Model
Aplikasi menggunakan dua model SQLAlchemy yang berelasi **One-to-Many**:
- `Category` (`categories`): menyimpan `id`, `name` (unik), dan `description`.
- `Product` (`products`): menyimpan `id`, `category_id` (Foreign Key ke `categories.id` dengan `ON DELETE CASCADE`), `name`, `price`, dan `stock`.
Satu `Category` dapat memiliki banyak `Product` (`Category.products` <-> `Product.category`).

## Instalasi & Konfigurasi `.env`
1. Masuk ke folder `IlyasRamadhan_123140016_pertemuan7` dan aktifkan `venv`.
2. Install paket:
   `pip install -e .`
3. Buat file `.env` dan sesuaikan kredensial PostgreSQL:
   `DATABASE_URL=postgresql+psycopg2://postgres:123456@localhost:5432/db_toko_123140016`
   `APP_PORT=6543`

## Migrasi Database dengan Alembic
`alembic revision --autogenerate -m "create categories and products tables"`
`alembic upgrade head`

## Menjalankan Server `pserve`
`pserve development.ini --reload`

## Menjalankan Unit Test (`pytest`)
`pytest -v`
