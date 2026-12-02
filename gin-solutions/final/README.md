# Todo API ฉบับสมบูรณ์

โปรเจกต์ Gin ที่รวม Health Check, Todo CRUD บน PostgreSQL และ Gin access log ใช้ Go 1.25 ขึ้นไป และ Docker ที่เปิดใช้งานอยู่

## เริ่มรันใน PowerShell

```powershell
Set-Location D:\training\gin-solutions\final
if (!(Test-Path .env)) { Copy-Item .env.example .env }
docker compose up -d --wait
go run ./cmd/api
```

เปิด PowerShell อีกหน้าต่างเพื่อทดสอบ API พอร์ตเริ่มต้นคือ 8080

```powershell
curl.exe -i http://127.0.0.1:8080/health
'{"title":"Learn Gin"}' | curl.exe -i -H "Content-Type: application/json" --data-binary "@-" http://127.0.0.1:8080/todos
curl.exe -i http://127.0.0.1:8080/todos
```

คำขอ Health Check ควรได้ `200` และคำขอสร้าง Todo ควรได้ `201` พร้อม ID ของรายการ ดู access log ในหน้าต่างที่รัน API

หากใช้ PostgreSQL ที่มีอยู่ ให้ตั้ง `DATABASE_URL` ใน `.env` และรัน `db/init.sql` กับฐานข้อมูลนั้นก่อนใช้ `go run ./cmd/api` ทดสอบโค้ดด้วย `go test ./...` จากโฟลเดอร์นี้
