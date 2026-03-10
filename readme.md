# Inventory Automation System

Sistem automasi inventory berbasis **FastAPI, PostgreSQL, ETL Pipeline,
dan Dashboard Analytics (Metabase)** yang dirancang untuk mensimulasikan
backend sistem **Warehouse Management System (WMS)** modern.

Project ini menunjukkan bagaimana sistem inventory modern
mengintegrasikan:

-   API ingestion transaksi
-   perhitungan stok otomatis
-   pipeline ETL
-   deteksi anomali stok
-   dashboard analitik inventory

Project ini dibuat sebagai **portfolio project untuk Backend Engineer,
Data Engineer, atau AI Engineer**.

------------------------------------------------------------------------

# Arsitektur Sistem

## System Architecture

    External Client / Warehouse System
                │
                ▼
         FastAPI Transaction API
                │
                ▼
            PostgreSQL Database
                │
       ┌────────┼────────┐
       ▼                 ▼
    Stock Calculation   Snapshot Job
       │                 │
       ▼                 ▼
    Metabase Dashboard   Alert System

------------------------------------------------------------------------

# Fitur Sistem

## 1. Inventory Transaction API

Endpoint utama:

    POST /transactions

Jenis transaksi yang didukung:

    IN          → barang masuk
    OUT         → barang keluar
    ADJUSTMENT  → koreksi stok

Validasi yang diterapkan:

-   stok tidak boleh negatif
-   validasi tipe transaksi
-   perhitungan stok berdasarkan warehouse

------------------------------------------------------------------------

## 2. Perhitungan Stok Otomatis

Stok dihitung dari **ledger transaksi inventory**.

Logika perhitungan:

    IN  → +qty
    OUT → -qty

Contoh query SQL:

``` sql
SELECT
sku,
SUM(
CASE
WHEN type='IN' THEN qty
WHEN type='OUT' THEN -qty
END
) AS stock
FROM transactions
GROUP BY sku;
```

------------------------------------------------------------------------

## 3. ETL Pipeline

File:

    etl/load_transactions.py

Fungsi:

-   membaca file CSV transaksi
-   memuat data ke database PostgreSQL

Digunakan untuk simulasi integrasi dengan sistem eksternal seperti:

-   ERP
-   Warehouse Management System
-   Supplier System

------------------------------------------------------------------------

## 4. Snapshot Job

File:

    jobs/snapshot_job.py

Fungsi:

-   membuat snapshot stok harian
-   menyimpan data historis inventory

Digunakan untuk analisis seperti:

-   inventory trend
-   stock monitoring
-   stock movement analysis

------------------------------------------------------------------------

## 5. Alert System

File:

    alerts/low_stock_alert.py

Fungsi:

-   mendeteksi stok yang berada di bawah **safety stock**
-   memberikan alert untuk kebutuhan reorder

------------------------------------------------------------------------

## 6. Data Generator

File:

    scripts/generate_inventory_data.py

Script ini digunakan untuk menghasilkan data simulasi.

Dataset yang dibuat:

    10 SKU
    2 warehouse
    1000 transaksi

Digunakan untuk menguji dashboard analytics.

------------------------------------------------------------------------

# Dashboard Analytics

Dashboard dibuat menggunakan:

    Metabase

Dashboard yang tersedia:

1.  Inventory Overview
2.  Stock Movement
3.  Top Moving Products
4.  Low Stock Detection

Dashboard ini membantu analisis:

-   pergerakan stok
-   produk paling banyak keluar
-   stok kritis
-   performa inventory

------------------------------------------------------------------------

# Struktur Project

    inventory-automation-system

    api/
      main.py
      routes/
      schemas/

    database/
      db.py

    services/
      stock_service.py

    etl/
      load_transactions.py

    jobs/
      snapshot_job.py

    alerts/
      low_stock_alert.py

    scripts/
      generate_inventory_data.py

------------------------------------------------------------------------

# Cara Menjalankan Project (Local Development)

## 1. Jalankan PostgreSQL

``` bash
docker compose up postgres
```

------------------------------------------------------------------------

## 2. Jalankan FastAPI Server

``` bash
uvicorn api.main:app --reload
```

API akan berjalan di:

    http://localhost:8000

------------------------------------------------------------------------

## 3. Generate Data Simulasi

``` bash
python scripts/generate_inventory_data.py
```

Script ini akan membuat:

    10 SKU
    2 warehouse
    1000 transaksi

------------------------------------------------------------------------

## 4. Jalankan Dashboard Metabase

``` bash
docker run -p 3000:3000 metabase/metabase
```

Buka di browser:

    http://localhost:3000

Kemudian hubungkan ke database PostgreSQL.

------------------------------------------------------------------------

# Dokumentasi API

Swagger UI tersedia di:

    http://localhost:8000/docs

Digunakan untuk:

-   testing endpoint
-   melihat schema API
-   dokumentasi otomatis FastAPI

------------------------------------------------------------------------

# Deployment Cloud

API dapat dideploy menggunakan:

    Google Cloud Run

Contoh deployment:

``` bash
gcloud run deploy inventory-api \
--source . \
--region asia-southeast2 \
--allow-unauthenticated
```

Setelah deploy berhasil, API akan memiliki URL publik.

------------------------------------------------------------------------

# Pengembangan Selanjutnya

Beberapa fitur yang dapat ditambahkan untuk meningkatkan sistem:

-   transfer inventory antar warehouse
-   prediksi reorder stok
-   deteksi dead stock
-   forecasting demand
-   integrasi ERP

------------------------------------------------------------------------

# Tujuan Project

Project ini dibuat untuk mendemonstrasikan kemampuan dalam:

-   backend development (FastAPI)
-   database design (PostgreSQL)
-   ETL pipeline
-   automation job
-   data analytics
-   system architecture

Project ini mensimulasikan **inventory backend system seperti yang
digunakan pada Warehouse Management System (WMS) atau ERP system**.