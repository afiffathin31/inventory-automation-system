``markdown
Inventory Automation System 🚀

Sistem automasi inventory modern berbasis FastAPI, PostgreSQL, ETL Pipeline, dan Dashboard Analytics (Metabase) yang mensimulasikan backend warehouse management system (WMS).

Portfolio project untuk Backend/Data/AI Engineer yang mendemonstrasikan:
• API ingestion transaksi real-time
• Perhitungan stok otomatis dari ledger
• ETL pipeline untuk data eksternal
• Deteksi low stock & alert system
• Analytics dashboard dengan Metabase

🏗️ Arsitektur Sistem

`mermaid
graph TD
    A[External Client / WMS / ERP] --> B[FastAPI Transaction API]
    B --> C[PostgreSQL Database]
    C --> D[Stock Engine]
    C --> E[Snapshot Job]
    C --> F[Low Stock Alert]
    D --> G[Metabase Dashboard]
    E --> G
    F --> H[Alert Notifications]
    
    style B fill:#4CAF50
    style C fill:#2196F3
    style G fill:#FF9800
`

✨ Fitur Utama
Transaction API /transactions (POST)
• IN: Barang masuk (+qty)
• OUT: Barang keluar (-qty)  
• ADJUSTMENT: Koreksi stok
• Validasi: No negative stock, warehouse validation

Real-time Stock Calculation
Stok dihitung dari transaction ledger:

`sql
SELECT 
    sku,
    warehouseid,
    SUM(CASE 
        WHEN type='IN' THEN qty 
        WHEN type='OUT' THEN -qty 
        ELSE 0 
    END) AS currentstock
FROM transactions 
GROUP BY sku, warehouseid;
`

ETL Pipeline etl/loadtransactions.py
• Load CSV transaksi ke PostgreSQL
• Simulasi integrasi ERP/WMS/Supplier

Daily Snapshot Job jobs/snapshotjob.py
• Snapshot stok harian untuk trend analysis
• Historical inventory monitoring

Low Stock Alert alerts/lowstockalert.py
• Deteksi stok < safetystock
• Auto-generate reorder alerts

📁 Struktur Project

`
inventory-automation-system/
├── api/
│   ├── main.py                 # FastAPI app
│   ├── routes/                 # API endpoints
│   └── schemas/                # Pydantic models
├── database/
│   └── db.py                   # DB connection
├── services/
│   └── stockservice.py        # Business logic
├── etl/
│   └── loadtransactions.py    # ETL pipeline
├── jobs/
│   └── snapshotjob.py         # Daily snapshots
├── alerts/
│   └── lowstockalert.py      # Alert system
├── scripts/
│   └── generateinventorydata.py # Test data
└── docker-compose.yml          # PostgreSQL
`

🚀 Cara Menjalankan (Local Development)
Setup Database
`bash
docker compose up postgres -d
`

Jalankan FastAPI Server
`bash
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
`
API ready di: http://localhost:8000

Generate Test Data
`bash
python scripts/generateinventory_data.py
`
Menghasilkan: 10 SKU, 2 warehouse, 1000+ transaksi

Metabase Dashboard
`bash
docker run -p 3000:3000 --name metabase metabase/metabase
`
Akses: http://localhost:3000 → Connect ke PostgreSQL

API Documentation
Swagger UI: http://localhost:8000/docs

☁️ Deployment ke Cloud
Google Cloud Run
`bash
gcloud run deploy inventory-api \
  --source . \
  --region asia-southeast2 \
  --allow-unauthenticated \
  --port 8000
`

🔮 Pengembangan Selanjutnya

| Fitur | Deskripsi |
|-------|-----------|
| Inter-warehouse Transfer | Pindah stok antar gudang |
| Demand Forecasting | Prediksi kebutuhan stok |
| Dead Stock Detection | Identifikasi stok mati |
| ERP Integration | Real SAP/Oracle integration |
| ML Reorder Point | AI-powered reorder optimization |

🎯 Tujuan Project

Demonstrasi kemampuan full-stack inventory system:

✅ Backend: FastAPI + PostgreSQL  
✅ Data Pipeline: ETL + Job Scheduling  
✅ Business Logic: Stock engine + validation  
✅ Analytics: Metabase dashboard  
✅ Monitoring: Alert system  

Simulasi real-world WMS/ERP backend system

👨‍💻 Dibuat dengan ❤️ untuk portfolio Backend/Data Engineer
`

