# คำสั่งสำหรับผู้สอน

คัดลอกโค้ดรายขั้นจาก `gin/index.html` โปรเจกต์ฉบับสมบูรณ์พร้อมคำสั่งรันอยู่ใน [final/](final/README.md) หากต้องการสร้าง Git repo แยกเพื่อสาธิต ให้รันจาก `D:\training`

```powershell
New-Item -ItemType Directory -Path 'gin-course'
Set-Location 'gin-course'
git init -b lesson/01-structure

$folders = @(
    'cmd/api', 'db', 'internal/config', 'internal/database',
    'internal/routes', 'internal/handlers', 'internal/services',
    'internal/models', 'internal/repositories'
)
foreach ($folder in $folders) {
    New-Item -ItemType Directory -Path $folder -Force | Out-Null
    New-Item -ItemType File -Path "$folder/.gitkeep" | Out-Null
}
git add --all
git commit -m "lesson 01: lay out Gin project"
```

หลัง `git switch` แต่ละครั้ง ให้คัดลอกไฟล์ตามหัวข้อ “เพิ่มหรือแก้ไฟล์” ของบทนั้นจากหน้า HTML แล้วค่อยรัน `git add` และ `git commit` ลบ `.gitkeep` ในโฟลเดอร์ที่มีไฟล์จริงแล้วได้ตามต้องการ

```powershell
git switch -c lesson/02-health
# คัดลอกไฟล์บท Health Check
git add --all
git commit -m "lesson 02: start Gin and load env configuration"

git switch -c lesson/03-create
# คัดลอกไฟล์บท Create และทำตามขั้นตอนลบเทสต์เดิมในหน้าเรียน
git add --all
git commit -m "lesson 03: connect PostgreSQL and create todos"

git switch -c lesson/04-read
# คัดลอกไฟล์บท Read
git add --all
git commit -m "lesson 04: list and read todos"

git switch -c lesson/05-update
# คัดลอกไฟล์บท Update
git add --all
git commit -m "lesson 05: update todos"

git switch -c lesson/06-delete
# คัดลอกไฟล์บท Delete
git add --all
git commit -m "lesson 06: delete todos"

git switch -c lesson/07-logging
# คัดลอกไฟล์บท Logging
git add --all
git commit -m "lesson 07: add Gin access logging"

git log --oneline --decorate --graph --all
```
