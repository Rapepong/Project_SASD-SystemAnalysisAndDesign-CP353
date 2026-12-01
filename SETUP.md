# คู่มือติดตั้งและใช้งาน Online Game Store

คู่มือนี้เริ่มจาก **เครื่อง Windows ที่ยังไม่มีอะไรติดตั้งเลย** ทำตามลำดับแล้วจะได้ระบบที่ run ได้ครบทั้ง 3 Tier

ติดตั้งได้ 2 วิธี เลือกวิธีเดียวพอ:

| | **วิธี A: Docker (แนะนำ)** | **วิธี B: ติดตั้ง PostgreSQL + pgAdmin เอง** |
|---|---|---|
| ต้องติดตั้ง | Visual Studio + Docker Desktop | Visual Studio + PostgreSQL 18 + pgAdmin 4 |
| สร้าง database | **อัตโนมัติ** (สร้างตาราง + ข้อมูลทดสอบให้เอง) | รัน SQL 2 ไฟล์ใน pgAdmin เอง |
| Database + API | run ใน Docker ด้วยคำสั่งเดียว | run API จาก Visual Studio |
| Client (WinForms) | run จาก Visual Studio | run จาก Visual Studio |
| เหมาะกับ | ทุกคน โดยเฉพาะคนที่อยากเริ่มเร็ว ไม่อยากตั้งค่า database | เครื่องที่เปิด Docker ไม่ได้ (เช่น BIOS ปิด virtualization) หรืออยากฝึกใช้ pgAdmin |

> ตัว Client เป็นโปรแกรมหน้าจอ Windows (WinForms) จึง run ใน Docker ไม่ได้ ทั้ง 2 วิธีต้อง run Client จาก Visual Studio (หรือ `dotnet run`) เหมือนกัน

| ส่วน | เนื้อหา |
|---|---|
| [1. ติดตั้งโปรแกรม](#1-ติดตั้งโปรแกรมที่ต้องใช้) | Visual Studio + .NET 10, Docker Desktop **หรือ** PostgreSQL + pgAdmin |
| [2. ดาวน์โหลดโปรเจกต์](#2-ดาวน์โหลดโปรเจกต์) | clone จาก GitHub หรือดาวน์โหลด ZIP |
| [3. วิธี A: Run ด้วย Docker](#3-วิธี-a-run-ด้วย-docker-แนะนำ) | `docker compose up` แล้วเปิด Client |
| [4. วิธี B: Run ด้วย PostgreSQL ในเครื่อง](#4-วิธี-b-run-ด้วย-postgresql--pgadmin-ในเครื่อง) | รัน SQL ใน pgAdmin แล้วเปิด API + Client |
| [5. ตรวจว่าทุกอย่างทำงาน](#5-ตรวจว่าทุกอย่างทำงาน-checklist) | checklist ทดสอบ |
| [6. วิธีใช้งานโปรแกรม](#6-วิธีใช้งานโปรแกรม) | บัญชีทดสอบ, ฝั่งลูกค้า, ฝั่งนักพัฒนาเกม |
| [7. ไฟล์ตั้งค่า](#7-ไฟล์ตั้งค่าทั้งหมด-configuration) | connection string, port, BaseUri |
| [8. Run ข้ามเครื่อง](#8-run-แบบ-3-tier-ข้ามเครื่อง-ไม่บังคับ) | Client อยู่คนละเครื่องกับ Server |
| [9. Run ด้วย Command Line](#9-run-ด้วย-command-line-ไม่ใช้-visual-studio) | ไม่ใช้ Visual Studio |
| [10. งานที่ต้องทำเป็นครั้งคราว](#10-งานที่ต้องทำเป็นครั้งคราว) | reset ข้อมูล, แก้ตาราง + scaffold, สร้างภาพ diagram |
| [11. แก้ปัญหาที่พบบ่อย](#11-แก้ปัญหาที่พบบ่อย-troubleshooting) | error ที่เจอบ่อยและวิธีแก้ |

---

## 1. ติดตั้งโปรแกรมที่ต้องใช้

### 1.1 Visual Studio 2026 Community (ฟรี) + .NET 10 — ต้องมีทั้ง 2 วิธี

1. ดาวน์โหลด **Visual Studio Community** จาก <https://visualstudio.microsoft.com/downloads/>
2. เปิดตัวติดตั้ง (Visual Studio Installer) ในหน้า **Workloads** ให้ติ๊ก 2 อย่างนี้:
   - ☑ **ASP.NET and web development** (สำหรับ `GameStore.Api`)
   - ☑ **.NET desktop development** (สำหรับ WinForms `GameStore.Client`)
3. ไปที่แท็บ **Individual components** ค้นคำว่า `.NET 10` แล้วตรวจว่าติ๊ก **.NET 10.0 SDK** (ปกติจะติ๊กมาให้แล้ว)
4. กด **Install** แล้วรอจนเสร็จ (อาจต้อง restart เครื่อง)
5. ตรวจว่าติดตั้ง .NET 10 แล้ว: เปิด **PowerShell** แล้วพิมพ์

   ```powershell
   dotnet --list-sdks
   ```

   ต้องเห็นบรรทัดที่ขึ้นต้นด้วย `10.` เช่น `10.0.403 [C:\Program Files\dotnet\sdk]`
   ถ้าไม่มี ให้ดาวน์โหลด **.NET 10 SDK** แยกจาก <https://dotnet.microsoft.com/download/dotnet/10.0>

> ใช้ Visual Studio 2022 รุ่นล่าสุดได้เหมือนกัน ถ้าติดตั้ง .NET 10 SDK แล้วและเปิดไฟล์ `.slnx` ได้

### 1.2 Docker Desktop — สำหรับวิธี A

1. ดาวน์โหลด **Docker Desktop for Windows** จาก <https://www.docker.com/products/docker-desktop/>
2. ติดตั้งโดยใช้ค่าเริ่มต้น (ติ๊ก **Use WSL 2 instead of Hyper-V**) แล้ว restart เครื่องถ้าตัวติดตั้งขอ
3. เปิด **Docker Desktop** จาก Start Menu ครั้งแรกจะให้ยอมรับข้อตกลง (Accept) และถามให้ sign in ซึ่ง**กด Skip ได้** ไม่ต้องมีบัญชี
4. รอจนมุมซ้ายล่างของ Docker Desktop ขึ้น **Engine running** (สีเขียว)
5. ตรวจใน PowerShell:

   ```powershell
   docker --version
   ```

   ```powershell
   docker compose version
   ```

> ถ้า Docker Desktop ขึ้นว่า **WSL** ยังไม่ได้ติดตั้ง ให้เปิด PowerShell แบบ **Run as administrator** แล้วพิมพ์ `wsl --install` จากนั้น restart เครื่อง
> ถ้าขึ้นว่า **Virtualization** ปิดอยู่ ต้องเข้า BIOS ไปเปิด (Intel VT-x / AMD-V / SVM) ถ้าทำไม่ได้ให้ใช้วิธี B แทน

### 1.3 PostgreSQL 18 + pgAdmin 4 — สำหรับวิธี B

1. ดาวน์โหลดตัวติดตั้ง **PostgreSQL 18 สำหรับ Windows** (ของ EDB) จาก <https://www.postgresql.org/download/windows/>
2. ระหว่างติดตั้ง:

   | หน้าจอ | ให้ตั้งค่า |
   |---|---|
   | Select Components | ☑ PostgreSQL Server, ☑ **pgAdmin 4**, ☑ Command Line Tools (Stack Builder ไม่ต้องติ๊กก็ได้) |
   | Password | ตั้งรหัสผ่านของ superuser **`postgres`** แล้ว**จดไว้ให้ดี** (ใช้ตอน login pgAdmin) |
   | Port | **`5432`** (ค่าเริ่มต้น ไม่ต้องเปลี่ยน) |
   | Locale | Default locale |

3. ติดตั้งเสร็จแล้ว PostgreSQL จะ run เป็น Windows Service ชื่อ `postgresql-x64-18` อัตโนมัติทุกครั้งที่เปิดเครื่อง

> ถ้าเครื่องมี PostgreSQL รุ่นอื่น (เช่น 16 หรือ 17) อยู่แล้ว ใช้รุ่นนั้นได้ ขอแค่ run อยู่ที่ port 5432
> ถ้าใช้ port อื่น ต้องแก้ connection string ในข้อ 7.1
>
> ใช้วิธี A ก็ยังติดตั้ง **pgAdmin 4 อย่างเดียว** ได้ ถ้าอยากเปิดดูข้อมูลใน database ของ Docker (ข้อ 3.6)

### 1.4 Git (ไม่บังคับ)

ใช้สำหรับ clone โปรเจกต์จาก GitHub ดาวน์โหลดจาก <https://git-scm.com/download/win> (กด Next ไปเรื่อย ๆ ได้)
ถ้าไม่อยากติดตั้ง ให้ดาวน์โหลดโปรเจกต์เป็น ZIP แทน (ข้อ 2)

### 1.5 Python 3 (ไม่บังคับ)

ใช้เฉพาะตอนต้องการสร้างภาพ diagram ใหม่ (ข้อ 10.3) ดาวน์โหลดจาก <https://www.python.org/downloads/>

---

## 2. ดาวน์โหลดโปรเจกต์

**วิธีที่ 1: Git**

```powershell
git clone https://github.com/Rapepong/Project_SASD-SystemAnalysisAndDesign-CP353.git
```

**วิธีที่ 2: ZIP** เปิดหน้า GitHub ของโปรเจกต์ → ปุ่มสีเขียว **Code** → **Download ZIP** → แตกไฟล์

> แนะนำให้วางโปรเจกต์ไว้ในโฟลเดอร์ธรรมดา เช่น `C:\Projects\GameStore`
> ไม่ควรวางในโฟลเดอร์ที่ sync กับ OneDrive เพราะ OneDrive อาจล็อกไฟล์ตอน build

โครงสร้างที่ควรเห็นหลังดาวน์โหลด:

```
GameStore.slnx          <- ไฟล์ที่ต้องเปิดใน Visual Studio
docker-compose.yml      <- ไฟล์สั่ง Docker (วิธี A)
database\               <- SQL script สำหรับสร้าง database
docker\                 <- สคริปต์เริ่มต้นของ database ใน Docker
GameStore.Api\  GameStore.Client\  GameStore.DataAccess\  GameStore.Contracts\  GameStore.Tests\
docs\
```

---

## 3. วิธี A: Run ด้วย Docker (แนะนำ)

Docker จะเปิด 2 container ให้:

| Container | คืออะไร | เข้าถึงจากเครื่องเราที่ |
|---|---|---|
| `db` | PostgreSQL 18 สร้าง database `gamestore` + ตาราง + ข้อมูลทดสอบให้อัตโนมัติ | `localhost:5433` |
| `api` | GameStore.Api (Domain Layer + Data Access Layer) | `http://localhost:5080` |

### 3.1 เปิด Database และ API

1. เปิด **Docker Desktop** รอจนขึ้น **Engine running**
2. เปิด PowerShell ที่โฟลเดอร์โปรเจกต์ (โฟลเดอร์ที่มี `docker-compose.yml`)
   วิธีง่าย ๆ: เปิดโฟลเดอร์ใน File Explorer → คลิกขวาที่พื้นที่ว่าง → **Open in Terminal**
3. พิมพ์

   ```powershell
   docker compose up -d --build
   ```

   ครั้งแรกจะดาวน์โหลด image ของ PostgreSQL และ .NET แล้ว build API (ประมาณ 3-10 นาที ขึ้นกับอินเทอร์เน็ต) ครั้งต่อไปจะเร็วมาก
4. ตรวจสถานะ

   ```powershell
   docker compose ps
   ```

   ต้องเห็น 2 บรรทัด: `gamestore-db-1` สถานะ `Up ... (healthy)` และ `gamestore-api-1` สถานะ `Up`
5. เปิด browser ไปที่ <http://localhost:5080/api/v1/games> ต้องได้ JSON รายการเกม

> ปิดเครื่องแล้วเปิดใหม่ ไม่ต้องสั่งอะไรเพิ่ม แค่เปิด Docker Desktop แล้ว container ทั้งสองจะเปิดตามเอง (ตั้ง `restart: unless-stopped` ไว้แล้ว) ข้อมูลใน database ยังอยู่ครบ

### 3.2 เปิด Client จาก Visual Studio

1. ดับเบิลคลิกไฟล์ **`GameStore.slnx`** ถ้ามีหน้าต่างถามเรื่องความปลอดภัยของโปรเจกต์ ให้เลือกเชื่อถือ (Trust)
2. รอ Visual Studio ดาวน์โหลด NuGet packages (ดูความคืบหน้าที่แถบล่างซ้าย) แล้ว **Build → Build Solution** (`Ctrl+Shift+B`)
3. ที่ปุ่ม ▶ Start ด้านบน กดลูกศรเลือกโปรไฟล์ **`Client only (API in Docker)`**
   (โปรไฟล์นี้มากับโปรเจกต์ในไฟล์ `GameStore.slnLaunch` แล้ว ไม่ต้องตั้งเอง)
4. กด **F5** จะขึ้นหน้าต่าง **เข้าสู่ระบบ** → login ด้วย `player1` / `pass1234`

> ⚠️ ตอนใช้ Docker **อย่าเปิด GameStore.Api จาก Visual Studio ซ้ำ** เพราะ API ใน Docker ใช้ port 5080 อยู่แล้ว (จะขึ้น `address already in use`)
> ถ้าในรายการไม่มีโปรไฟล์นี้ (Visual Studio รุ่นเก่า) ให้คลิกขวาที่ `GameStore.Client` → **Set as Startup Project** แล้วกด F5 แทน

### 3.3 คำสั่ง Docker ที่ใช้บ่อย

รันในโฟลเดอร์โปรเจกต์ทุกคำสั่ง

| ต้องการ | คำสั่ง |
|---|---|
| เปิดทั้งหมด | `docker compose up -d` |
| ดูสถานะ | `docker compose ps` |
| ดู log ของ API (มี SQL ที่ EF สร้างด้วย) กด `Ctrl+C` เพื่อออก | `docker compose logs -f api` |
| ดู log ของ database | `docker compose logs db` |
| ปิดทั้งหมด (ข้อมูลยังอยู่) | `docker compose down` |
| **Reset ข้อมูล** กลับเป็นข้อมูลทดสอบเริ่มต้น | `docker compose down -v` แล้วตามด้วย `docker compose up -d` |
| แก้โค้ดฝั่ง API แล้วอยากให้ Docker ใช้โค้ดใหม่ | `docker compose up -d --build` |
| แก้ไฟล์ `database/2_create_tables.sql` แล้วอยากให้มีผล | `docker compose down -v` แล้วตามด้วย `docker compose up -d` |

> ไฟล์ SQL จะถูกรัน**เฉพาะครั้งแรก**ที่ database ยังว่างเท่านั้น จึงต้องใช้ `down -v` (ลบ volume ข้อมูล) ทุกครั้งที่อยากให้รันใหม่

### 3.4 เปิด Database ใน Docker อย่างเดียว แล้ว run API จาก Visual Studio

ใช้ตอนกำลังแก้โค้ดฝั่ง API และอยากตั้ง breakpoint debug (ไม่ต้องติดตั้ง PostgreSQL เอง)

1. ปิด API ใน Docker แล้วเปิดเฉพาะ database

   ```powershell
   docker compose stop api
   ```

   ```powershell
   docker compose up -d db
   ```

2. ใน Visual Studio เลือกโปรไฟล์ **`API + Client (DB in Docker)`** แล้วกด **F5**
   (โปรไฟล์นี้ใช้ launch profile `http-docker-db` ของ API ซึ่งต่อ database ที่ `localhost:5433`)
3. เลิกใช้แล้วอยากกลับไปใช้ API ใน Docker: ปิดโปรแกรมใน Visual Studio แล้วรัน `docker compose up -d`

### 3.5 รายละเอียดของไฟล์ Docker

| ไฟล์ | หน้าที่ |
|---|---|
| `docker-compose.yml` | กำหนด 2 service (`db`, `api`), port, connection string, เวลาไทย (`TZ: Asia/Bangkok`) และ volume เก็บข้อมูล `gamestore-data` |
| `GameStore.Api/Dockerfile` | build API แบบ 2 ขั้น: ใช้ .NET SDK compile แล้ว copy ผลลัพธ์ไปใส่ image `aspnet` ที่เล็กกว่า |
| `docker/initdb/init.sql` | รันครั้งแรกครั้งเดียว: สร้าง role `gamestore_app` แล้วรัน `database/2_create_tables.sql` (ไฟล์เดียวกับวิธี B) |
| `.dockerignore` | ไม่ส่ง `bin/`, `obj/`, `docs/`, Client, Tests เข้าไปตอน build |

ใน Docker ตัว API ต่อ database ด้วยชื่อ service **`db`** port `5432` (ภายใน network ของ Docker) ส่วนจากเครื่องเราต่อผ่าน **`localhost:5433`**
ใช้ 5433 เพื่อไม่ให้ชนกับ PostgreSQL ที่อาจติดตั้งไว้ในเครื่องแล้ว (5432)

### 3.6 ดูข้อมูลใน Database ของ Docker

**วิธีที่ 1: pgAdmin 4** (ติดตั้งแค่ pgAdmin ก็พอ)

1. pgAdmin → คลิกขวา **Servers** → **Register → Server...**
2. แท็บ General: Name = `GameStore (Docker)`
3. แท็บ Connection:

   | ช่อง | ค่า |
   |---|---|
   | Host name/address | `localhost` |
   | Port | **`5433`** |
   | Maintenance database | `gamestore` |
   | Username | `postgres` |
   | Password | `postgres` |

4. กด **Save** → เปิด Databases → `gamestore` → คลิกขวา → **Query Tool**

**วิธีที่ 2: Command line** (ไม่ต้องติดตั้งอะไรเพิ่ม)

```powershell
docker compose exec db psql -U gamestore_app -d gamestore
```

พิมพ์ SQL ได้เลย เช่น `SELECT id, username, role FROM users;` พิมพ์ `\q` เพื่อออก

> รหัสผ่าน `postgres` ของ container นี้คือ `postgres` ใช้ได้เฉพาะใน Docker บนเครื่องเรา ไม่เกี่ยวกับ PostgreSQL ที่ติดตั้งในเครื่อง

---

## 4. วิธี B: Run ด้วย PostgreSQL + pgAdmin ในเครื่อง

### 4.1 เชื่อมต่อ server ใน pgAdmin

1. เปิด **pgAdmin 4** จาก Start Menu
2. แถบซ้าย (Object Explorer) คลิก **Servers** → **PostgreSQL 18** → ใส่รหัสผ่านของ `postgres` ที่ตั้งไว้ตอนติดตั้ง

### 4.2 สร้าง ROLE และ DATABASE (ไฟล์ที่ 1) — ทำครั้งเดียวต่อเครื่อง

1. คลิกขวาที่ database **`postgres`** (อยู่ใต้ Databases) → **Query Tool**
2. ในหน้าต่าง Query Tool กดไอคอน **Open File** (รูปโฟลเดอร์) → เลือก `database\1_create_database.sql`
3. **ต้องรันทีละคำสั่ง** (ห้ามกด F5 ทั้งไฟล์ เพราะ `CREATE DATABASE` รันพร้อมคำสั่งอื่นไม่ได้)
   1. ลากเมาส์ highlight บรรทัด `CREATE ROLE gamestore_app LOGIN ENCRYPTED PASSWORD 'GameStore01f2e2fa';` → กด **F5** (หรือปุ่ม ▶ Execute)
      → ด้านล่างต้องขึ้น `CREATE ROLE`
   2. highlight บรรทัด `CREATE DATABASE gamestore OWNER gamestore_app;` → กด **F5**
      → ต้องขึ้น `CREATE DATABASE`
4. คลิกขวาที่ **Databases** ในแถบซ้าย → **Refresh** จะเห็น database **`gamestore`** เพิ่มขึ้นมา

> `gamestore_app` คือ user ที่โปรแกรมใช้ต่อ database (ไม่ใช้ `postgres` เพราะสิทธิ์มากเกินไป)
> รหัสผ่าน `GameStore01f2e2fa` ต้องตรงกับใน `GameStore.Api/appsettings.json`

### 4.3 สร้าง TABLE และข้อมูลทดสอบ (ไฟล์ที่ 2)

1. คลิกขวาที่ database **`gamestore`** → **Query Tool**
   (ตรวจหัวแท็บว่าเขียนว่า `gamestore/postgres@PostgreSQL 18` ไม่ใช่ `postgres/...`)
2. Open File → เลือก `database\2_create_tables.sql`
3. กด **F5 ทั้งไฟล์** (ไม่ต้อง highlight) → ด้านล่างต้องขึ้น `Query returned successfully`
   (มี NOTICE ว่า `table ... does not exist, skipping` ได้ เป็นเรื่องปกติในการรันครั้งแรก)
4. ตรวจผลด้วยการลบโค้ดในหน้าต่าง แล้วพิมพ์

   ```sql
   SELECT id, username, role FROM users;
   ```

   กด F5 ต้องได้ 3 แถว: `player1`, `player2` (role 0) และ `dev1` (role 1)

> **ไฟล์นี้รันซ้ำได้ทุกเมื่อ** เมื่ออยากล้างข้อมูลทั้งหมด (รวมเกมและรูปปกที่สร้างเพิ่ม) กลับเป็นค่าเริ่มต้น

### 4.4 เปิดและ Run ใน Visual Studio

1. ดับเบิลคลิกไฟล์ **`GameStore.slnx`** ถ้ามีหน้าต่างถามเรื่องความปลอดภัยของโปรเจกต์ ให้เลือกเชื่อถือ (Trust)
2. รอ Visual Studio ดาวน์โหลด NuGet packages แล้ว **Build → Build Solution** (`Ctrl+Shift+B`)
   → หน้าต่าง Output ต้องขึ้น `Build: 5 succeeded, 0 failed`
3. ที่ปุ่ม ▶ Start ด้านบน กดลูกศรเลือกโปรไฟล์ **`API + Client`** (เปิด API และ Client พร้อมกัน)
4. กด **F5** จะมี 3 อย่างเปิดขึ้นมา:
   - หน้าต่าง console ของ **GameStore.Api** แสดง `Now listening on: http://localhost:5080`
   - browser เปิดหน้า `http://localhost:5080/openapi/v1.json` (spec ของ REST API)
   - หน้าต่าง **เข้าสู่ระบบ** ของ Game Store
5. ครั้งแรก Windows Firewall อาจถามว่าอนุญาตให้ `GameStore.Api` ใช้ network ไหม ถ้า run เครื่องเดียวกดยกเลิกได้ ถ้าจะ run ข้ามเครื่อง (ข้อ 8) ให้อนุญาตเฉพาะ **Private network**
6. login ด้วย `player1` / `pass1234`

> ถ้าในรายการไม่มีโปรไฟล์ `API + Client` (Visual Studio รุ่นเก่า) ให้ตั้งเอง: คลิกขวาที่ **Solution 'GameStore'** → **Configure Startup Projects...** → **Multiple startup projects** → ตั้ง `GameStore.Api` = **Start**, `GameStore.Client` = **Start** (ให้ Api อยู่บน) → OK
>
> ถ้าหน้าต่าง login ขึ้น "เชื่อมต่อ server ไม่ได้" ทันที แปลว่า Client เปิดก่อน API พร้อม ให้รอ 2-3 วินาทีแล้วกดเข้าสู่ระบบใหม่

---

## 5. ตรวจว่าทุกอย่างทำงาน (Checklist)

| # | ทดสอบ | ผลที่ถูกต้อง |
|---|---|---|
| 1 | เปิด browser ไปที่ <http://localhost:5080/api/v1/games> | ได้ JSON รายการเกม 16 เกม |
| 2 | login `player1` / `pass1234` | เห็นหน้าร้าน มีการ์ดเกม และเมนู "ตะกร้า (1)" |
| 3 | กด genre **Horror** ในแถบซ้าย | เหลือ 2 เกม |
| 4 | เมนู **Game List** | มี 4 เกม และ *Farmstead Days* คืนเงินได้ |
| 5 | ออกจากระบบ → login `player2` → ตะกร้า → ชำระเงินด้วย `222-2-22222-2` | ขึ้นข้อความ "ยอดเงินในบัญชีไม่เพียงพอ" (HTTP 402) |
| 6 | ออกจากระบบ → login `dev1` / `pass1234` | มีเมนู **จัดการเกม** เพิ่มขึ้น |
| 7 | จัดการเกม → **สร้างเกมใหม่** → กรอกชื่อ ราคา เลือก genre → **เลือกรูปปก...** → เลือก `docs\sample-covers\pixel-raiders.png` → **บันทึก** | เกมขึ้นในตารางพร้อมรูปปก |
| 8 | ดูข้อมูลรูปใน database ด้วย SQL `SELECT game_id, content_type, octet_length(data) FROM game_images;` (วิธี A ดูข้อ 3.6, วิธี B ใช้ Query Tool ของ `gamestore`) | เห็นรูปที่เพิ่ง upload (ขนาดประมาณ 20,000 bytes) |
| 9 | ออกจากระบบ → login `player1` → หน้าร้าน | เกมใหม่แสดงรูปปกจริง |
| 10 | Visual Studio → **Test → Run All Tests** | 19 tests ผ่านทั้งหมด |

---

## 6. วิธีใช้งานโปรแกรม

### 6.1 บัญชีทดสอบ

| Username | Password | ประเภท | สถานะเริ่มต้น |
|---|---|---|---|
| `player1` | `pass1234` | ลูกค้า (Customer) | มี 4 เกมใน Game List, มี 1 เกมในตะกร้า |
| `player2` | `pass1234` | ลูกค้า (Customer) | Game List ว่าง, ในตะกร้ามีเกมราคา ฿1,590 |
| `dev1` | `pass1234` | **นักพัฒนาเกม (Developer)** สตูดิโอ Ironclad Games | เป็นเจ้าของเกม *Kingdoms of Ash* และ *Tactics Arena* |

| บัญชีธนาคาร (จำลอง) | ยอดเงิน | ใช้ทดสอบ |
|---|---|---|
| `111-1-11111-1` | 5,000 | ซื้อสำเร็จ |
| `222-2-22222-2` | 300 | **เงินไม่พอ** (ถูกปฏิเสธ) |
| `999-9-99999-9` | 100,000 | บัญชีเงินเยอะ |

สมัครสมาชิกใหม่ได้จากหน้า login กดลิงก์ **ยังไม่มีบัญชี? สมัครสมาชิก** ถ้าจะเป็นนักพัฒนาเกมให้ติ๊ก **สมัครเป็นนักพัฒนาเกม (Developer)**

### 6.2 ฝั่งลูกค้า (Customer)

| ต้องการ | ทำอย่างไร |
|---|---|
| ค้นหาเกม | เมนู **ร้านค้า** → พิมพ์ชื่อในช่อง "ค้นหาชื่อเกม..." แล้วกด **ค้นหา** หรือกดแนวเกม (genre) ในแถบซ้าย |
| ดูรายละเอียดเกม | คลิกที่การ์ดเกม |
| ใส่ตะกร้า | กด **ใส่ตะกร้า** (เกมที่มีอยู่แล้วใน Game List จะขึ้นว่า "มีใน Game List แล้ว") |
| ชำระเงิน | เมนู **ตะกร้า** → **ชำระเงิน** → กรอกเลขบัญชีธนาคารจำลอง → **ยืนยันชำระเงิน** เกมจะเข้า Game List ทันที |
| เล่นเกม | เมนู **Game List** → เลือกเกมในตาราง → **▶ เล่น** (จำลองการเล่นครั้งละ 30 นาที) |
| ขอคืนเงิน | เมนู **Game List** → เลือกเกมในตาราง → **ขอคืนเงิน** → ใส่เหตุผล → ยืนยัน เงินจะคืนเข้าบัญชีเดิมที่ใช้จ่าย |
| ดูประวัติ | เมนู **ประวัติการซื้อ** (มีประวัติการคืนเงินด้วย) |

**กฎการคืนเงิน**: ซื้อมาไม่เกิน **14 วัน** และเล่นรวม**ไม่ถึง 2 ชั่วโมง** (เงื่อนไขเดียวกับ Steam) คืนแล้วเกมจะหายจาก Game List

### 6.3 ฝั่งนักพัฒนาเกม (Developer)

| ต้องการ | ทำอย่างไร |
|---|---|
| ดูเกมของตัวเอง + ยอดขาย + รายได้ | เมนู **จัดการเกม** |
| สร้างเกมใหม่ | **+ สร้างเกมใหม่** → กรอกชื่อ คำอธิบาย ราคา วันวางจำหน่าย เลือกแนวเกมอย่างน้อย 1 แนว → **บันทึก** |
| ใส่ / เปลี่ยน / ลบรูปปก | ในหน้าสร้าง/แก้ไขเกม กด **เลือกรูปปก...** (PNG หรือ JPEG ไม่เกิน 2 MB) หรือ **ลบรูป** แล้วกด **บันทึก** รูปจะถูกเก็บใน PostgreSQL |
| แก้ราคา / รายละเอียด | เลือกเกมในตาราง → **แก้ไขเกม / เปลี่ยนรูปปก** (เปลี่ยนราคาไม่กระทบคำสั่งซื้อเก่า) |
| หยุดขาย | เอาเครื่องหมาย **วางขายในร้าน** ออก เกมจะหายจากหน้าร้าน แต่คนที่ซื้อไปแล้วยังมีอยู่ใน Game List |

รูปปกตัวอย่างสำหรับทดลองอยู่ใน `docs\sample-covers\` (`pixel-raiders.png`, `lotus-temple.jpg`)

---

## 7. ไฟล์ตั้งค่าทั้งหมด (Configuration)

ปกติ**ไม่ต้องแก้อะไร** แก้เฉพาะกรณีที่เครื่องตั้งค่าไม่เหมือนกัน

### 7.1 Connection string ไปยัง PostgreSQL

| ใช้กับ | อยู่ที่ | ค่า |
|---|---|---|
| วิธี B (API ใน Visual Studio + PostgreSQL ในเครื่อง) | `GameStore.Api/appsettings.json` | `Host=localhost; Port=5432; ...` |
| ข้อ 3.4 (API ใน Visual Studio + DB ใน Docker) | `GameStore.Api/Properties/launchSettings.json` โปรไฟล์ `http-docker-db` | `Host=localhost; Port=5433; ...` |
| วิธี A (API ใน Docker) | `docker-compose.yml` → `ConnectionStrings__GameStore` | `Host=db; Port=5432; ...` |

```json
"ConnectionStrings": {
  "GameStore": "Host=localhost; Port=5432; Database=gamestore; Username=gamestore_app; Password=GameStore01f2e2fa"
}
```

| ส่วน | ความหมาย | แก้เมื่อ |
|---|---|---|
| `Host` | เครื่องที่ run PostgreSQL | database อยู่คนละเครื่องกับ API |
| `Port` | port ของ PostgreSQL | ตอนติดตั้งไม่ได้ใช้ 5432 |
| `Database` | ชื่อ database | ตั้งชื่อ database ไม่เหมือนในไฟล์ 1 |
| `Username` / `Password` | user ที่สร้างในไฟล์ 1 | เปลี่ยนรหัสผ่าน role (ข้อ 10.5) |

### 7.2 Port ของ API

- Visual Studio: `GameStore.Api/Properties/launchSettings.json` → `"applicationUrl": "http://localhost:5080"`
- Docker: `docker-compose.yml` → `ports: "5080:8080"` (เลขซ้ายคือ port บนเครื่องเรา)

ถ้า port 5080 ถูกโปรแกรมอื่นใช้อยู่ ให้เปลี่ยนเลข port ที่นี่ **และ** แก้ `BaseUri` ของ Client (ข้อ 7.3) ให้ตรงกัน

### 7.3 `GameStore.Client/appsettings.json` — ที่อยู่ของ API ที่ Client จะเรียก

```json
{
  "BaseUri": "http://localhost:5080/api/v1/"
}
```

- ต้องลงท้ายด้วย `/api/v1/`
- ใช้ `http` ไม่ใช่ `https`
- ใช้ได้ทั้งวิธี A และ B โดยไม่ต้องแก้ เพราะทั้งคู่เปิด API ที่ port 5080
- ไฟล์นี้ตั้งเป็น **Copy always** ไว้ใน `GameStore.Client.csproj` แล้ว ถ้าแก้ไฟล์ ให้ build ใหม่ 1 ครั้งเพื่อให้ copy ไปที่ `bin\`

### 7.4 ค่าที่กำหนดไว้ในโค้ด (เปลี่ยนได้ถ้าจำเป็น)

| ค่า | อยู่ที่ | ค่าปัจจุบัน |
|---|---|---|
| ขนาดรูปปกสูงสุด | `GameStore.Api/Domain/Rules/ImageRules.cs` (`MaxBytes`), `GameStore.Client/Forms/GameEditorForm.cs` (`MaxImageBytes`), CHECK ใน `2_create_tables.sql` | 2 MB (ต้องแก้ทั้ง 3 ที่ให้ตรงกัน) |
| ขนาด request สูงสุดตอน upload | `DevelopersController.UploadImage` (`[RequestSizeLimit]`) | 5 MB |
| กฎคืนเงิน | `GameStore.Api/Domain/Rules/RefundPolicy.cs` | 14 วัน / เล่นไม่ถึง 120 นาที |
| เวลาเล่นต่อการกด "เล่น" | `LibraryService.SimulatedSessionMinutes` | 30 นาที |
| ราคาเกมสูงสุด | `DeveloperGameService.MaxPrice` | 100,000 บาท |
| time-out ของ Client | `GameStore.Client/Services/RestUtil.cs` | 10 วินาที |

---

## 8. Run แบบ 3-Tier ข้ามเครื่อง (ไม่บังคับ)

ใช้ตอนสาธิตว่า Client อยู่คนละเครื่องกับ Server ได้จริง (Client ไม่ต้องรู้จัก database เลย)

**เครื่อง Server** (มี Database + API):

1. ดูเลข IP ของเครื่อง: เปิด PowerShell พิมพ์ `ipconfig` แล้วจดค่า **IPv4 Address** เช่น `192.168.1.20`
2. เปิด API ให้รับการเชื่อมต่อจากเครื่องอื่น
   - **วิธี A (Docker)**: `docker compose up -d` ได้เลย Docker เปิด port 5080 ให้เครื่องอื่นเข้าถึงอยู่แล้ว
   - **วิธี B**: ทำข้อ 4.1-4.3 แล้ว run API ด้วย `0.0.0.0` แทน `localhost`

     ```powershell
     dotnet run --project GameStore.Api --launch-profile http --urls http://0.0.0.0:5080
     ```

3. อนุญาต port 5080 ใน Windows Defender Firewall (Private network เท่านั้น) หรือกด Allow ตอน Windows ถาม

**เครื่อง Client** (ต้องมีแค่ .NET 10 และไฟล์โปรเจกต์ ไม่ต้องมี PostgreSQL หรือ Docker):

1. แก้ `GameStore.Client/appsettings.json` เป็น IP ของเครื่อง Server

   ```json
   { "BaseUri": "http://192.168.1.20:5080/api/v1/" }
   ```

2. run เฉพาะ Client

   ```powershell
   dotnet run --project GameStore.Client
   ```

> ทั้งสองเครื่องต้องอยู่ใน network วงเดียวกัน (Wi-Fi เดียวกัน) Wi-Fi ของมหาวิทยาลัยบางวงจะกันไม่ให้เครื่องคุยกันเอง ถ้าเชื่อมต่อไม่ได้ให้ลองใช้ hotspot มือถือ

---

## 9. Run ด้วย Command Line (ไม่ใช้ Visual Studio)

เปิด PowerShell ที่โฟลเดอร์โปรเจกต์ (โฟลเดอร์ที่มี `GameStore.slnx`)

Build ทั้งหมด:

```powershell
dotnet build GameStore.slnx
```

**วิธี A**: เปิด database + API ด้วย Docker แล้ว run Client

```powershell
docker compose up -d --build
```

```powershell
dotnet run --project GameStore.Client
```

**วิธี B**: Terminal ที่ 1 run API (ปล่อยเปิดไว้)

```powershell
dotnet run --project GameStore.Api --launch-profile http
```

Terminal ที่ 2 run Client

```powershell
dotnet run --project GameStore.Client
```

Run unit tests (ไม่ต้องมี database):

```powershell
dotnet test GameStore.Tests
```

---

## 10. งานที่ต้องทำเป็นครั้งคราว

### 10.1 Reset ข้อมูลกลับเป็นค่าเริ่มต้น

ข้อมูลที่สร้างเพิ่มทั้งหมด (สมาชิกใหม่ เกมใหม่ รูปปก คำสั่งซื้อ) จะหายไป

- **วิธี A**:

  ```powershell
  docker compose down -v
  ```

  ```powershell
  docker compose up -d
  ```

- **วิธี B**: รันไฟล์ `database\2_create_tables.sql` ทั้งไฟล์อีกครั้งใน Query Tool ของ `gamestore` (ข้อ 4.3)

### 10.2 แก้ตาราง แล้ว Scaffold EF ใหม่ (DB-First ตามชีต 11)

1. ติดตั้งเครื่องมือ `dotnet-ef` (ครั้งเดียวต่อเครื่อง)

   ```powershell
   dotnet tool install --global dotnet-ef --version 10.*
   ```

2. แก้ `database\2_create_tables.sql` แล้วสร้าง database ใหม่
   - วิธี A: `docker compose down -v` แล้ว `docker compose up -d db`
   - วิธี B: รันไฟล์ใหม่ใน pgAdmin (ข้อ 4.3)
3. build 1 ครั้ง แล้ว scaffold model ใหม่ (รันในโฟลเดอร์ `GameStore.DataAccess`)
   **ถ้าใช้ Docker ให้เปลี่ยน `Port=5432` เป็น `Port=5433`**

   ```powershell
   cd GameStore.DataAccess
   ```

   ```powershell
   dotnet ef dbcontext scaffold "Host=localhost; Port=5432; Database=gamestore; Username=gamestore_app; Password=GameStore01f2e2fa" Npgsql.EntityFrameworkCore.PostgreSQL --data-annotations --output-dir Models --context GameStoreContext --context-dir . --namespace GameStore.DataAccess.Models --context-namespace GameStore.DataAccess --no-onconfiguring --force
   ```

4. `--force` จะเขียนทับไฟล์ใน `Models\` และ `GameStoreContext.cs` **แต่ไม่ยุ่งกับไฟล์ที่เราเขียนเอง** คือ `Models\Model.cs`, `GameStoreContext.Custom.cs` และ `Gateways\`
5. ถ้าเพิ่ม column ที่ต้องใช้ตอนสร้าง object ให้แก้ constructor ใน `Models\Model.cs` ด้วย แล้ว build ใหม่
6. ถ้าใช้ API ใน Docker ให้ `docker compose up -d --build` เพื่อ build API ใหม่ด้วย

> ข้อควรระวัง: column ที่เป็น `boolean` ไม่ควรใส่ `DEFAULT true` เพราะ EF จะไม่ส่งค่า `false` ไปตอน INSERT (ดูหมายเหตุใน `2_create_tables.sql` ที่ table `games`)

### 10.3 สร้างภาพ Diagram ใหม่

ภาพ diagram ใน `docs\diagrams\` สร้างจากสคริปต์ (ต้องมี Python 3 และ Microsoft Edge)

```powershell
python docs/diagrams/source/generate_diagrams.py docs/diagrams
```

```powershell
powershell -ExecutionPolicy Bypass -File docs/diagrams/source/export_png.ps1
```

คำสั่งแรกสร้างไฟล์ `.svg` และคำสั่งที่สองแปลงเป็น `.png` (ความละเอียด 2 เท่า) ไว้ใน `docs\diagrams\png\`
ไฟล์ต้นฉบับสำหรับเครื่องมือของวิชาอยู่ที่ `docs\c4\workspace.dsl` (Structurizr), `docs\uml\*.puml` (PlantUML) และ `database\gamestore.dbml` (dbdiagram.io)

### 10.4 ดูรูปปกที่เก็บใน database

```sql
SELECT g.id, g.title, i.content_type, octet_length(i.data) AS bytes, i.uploaded_at
FROM game_images i JOIN games g ON g.id = i.game_id;
```

หรือเปิด browser ไปที่ `http://localhost:5080/api/v1/games/{id}/image` (แทน `{id}` ด้วยเลขเกม) จะเห็นรูปเลย

### 10.5 เปลี่ยนรหัสผ่านของ `gamestore_app`

1. รันคำสั่งนี้ในฐานะ `postgres` (วิธี B: Query Tool ของ `postgres`, วิธี A: `docker compose exec db psql -U postgres`)

   ```sql
   ALTER ROLE gamestore_app WITH PASSWORD 'รหัสใหม่';
   ```

2. แก้ `Password=` ให้ตรงกันในทุกที่ที่ใช้ (ข้อ 7.1) และใน `docker/initdb/init.sql` ถ้าใช้ Docker

---

## 11. แก้ปัญหาที่พบบ่อย (Troubleshooting)

### Docker

| อาการ / ข้อความ error | สาเหตุ | วิธีแก้ |
|---|---|---|
| `failed to connect to the docker API at npipe:////./pipe/dockerDesktopLinuxEngine` | Docker Desktop ยังไม่ได้เปิด หรือกำลังเปิดอยู่ | เปิด Docker Desktop รอจนขึ้น **Engine running** แล้วรันคำสั่งใหม่ |
| `docker: command not found` / `'docker' is not recognized` | ยังไม่ได้ติดตั้ง หรือยังไม่ได้ปิด-เปิด terminal ใหม่หลังติดตั้ง | ติดตั้งตามข้อ 1.2 แล้วเปิด PowerShell ใหม่ |
| Docker Desktop ขึ้น `WSL needs updating` / `Virtualization support not detected` | ยังไม่มี WSL 2 หรือ BIOS ปิด virtualization | รัน `wsl --update` (หรือ `wsl --install`) แบบ administrator แล้ว restart ถ้ายังไม่ได้ให้เปิด virtualization ใน BIOS หรือใช้วิธี B |
| `Bind for 0.0.0.0:5080 failed: port is already allocated` | มี API อีกตัวใช้ port 5080 อยู่ (เช่นเปิดจาก Visual Studio ค้างไว้) | ปิด API ใน Visual Studio / ปิด `GameStore.Api.exe` ใน Task Manager แล้ว `docker compose up -d` ใหม่ |
| `Bind for 0.0.0.0:5433 failed: port is already allocated` | มีโปรแกรมอื่นใช้ port 5433 | แก้ `"5433:5432"` ใน `docker-compose.yml` เป็นเลขอื่น เช่น `"5434:5432"` (และแก้ `http-docker-db` ใน launchSettings ถ้าใช้) |
| เปิด API ใน Visual Studio แล้วขึ้น `address already in use` | API ใน Docker เปิดอยู่แล้ว | ใช้โปรไฟล์ `Client only (API in Docker)` หรือ `docker compose stop api` ก่อน (ข้อ 3.4) |
| `docker compose ps` เห็น `api` สถานะ `Restarting` หรือ `Exited` | API ต่อ database ไม่ได้ | ดูสาเหตุด้วย `docker compose logs api` และ `docker compose logs db` |
| แก้ `2_create_tables.sql` แล้วข้อมูลไม่เปลี่ยน | สคริปต์รันเฉพาะตอน database ว่าง | `docker compose down -v` แล้ว `docker compose up -d` |
| แก้โค้ด API แล้วผลลัพธ์ยังเหมือนเดิม | Docker ยังใช้ image เก่า | `docker compose up -d --build` |
| build ช้ามาก / ดาวน์โหลด image ไม่ได้ | อินเทอร์เน็ตช้า หรือ Wi-Fi บล็อก Docker Hub | รอให้จบ หรือลองเปลี่ยน network (ครั้งต่อไปจะใช้ cache) |
| เวลาในประวัติการซื้อไม่ตรงกับเวลาจริง | database สร้างไว้ก่อนตั้งเวลาไทย | `docker compose down -v` แล้ว `docker compose up -d --build` |

### Database / pgAdmin (วิธี B)

| อาการ / ข้อความ error | สาเหตุ | วิธีแก้ |
|---|---|---|
| `CREATE DATABASE cannot run inside a transaction block` | กด F5 ทั้งไฟล์ 1 | highlight ทีละคำสั่งแล้วกด F5 (ข้อ 4.2) |
| `role "gamestore_app" already exists` | เคยรันไฟล์ 1 ไปแล้ว | ไม่ต้องทำอะไร ข้ามไปขั้นต่อไป |
| `database "gamestore" already exists` | เคยสร้างแล้ว | ไม่ต้องทำอะไร ข้ามไปข้อ 4.3 |
| API ขึ้น `password authentication failed for user "gamestore_app"` | ยังไม่ได้สร้าง role หรือรหัสผ่านไม่ตรง | รันไฟล์ 1 หรือ `ALTER ROLE` ตามข้อ 10.5 |
| API ขึ้น `database "gamestore" does not exist` | ยังไม่ได้ `CREATE DATABASE` | ทำข้อ 4.2 ขั้นที่ 2 |
| API ขึ้น `relation "games" does not exist` หรือ `column ... does not exist` และ Client ได้ error 500 ทุกหน้า | ยังไม่ได้รันไฟล์ 2, รันผิด database หรือ database เป็นของเก่า | รันไฟล์ 2 ใน Query Tool ของ **`gamestore`** (ดูชื่อบนแท็บ) |
| รันไฟล์ 2 แล้วขึ้น `must be owner of table ...` | เคยสร้างตารางด้วย user `postgres` มาก่อน | ใน Query Tool ของ `postgres` รัน `DROP DATABASE gamestore;` แล้วทำข้อ 4.2 (เฉพาะ CREATE DATABASE) และ 4.3 ใหม่ |
| `connection refused` / `could not connect to server` ที่ port 5432 | PostgreSQL service ไม่ได้ run | เปิด **Services** (กด Win+R พิมพ์ `services.msc`) → หา `postgresql-x64-18` → Start |
| ลืมรหัสผ่าน `postgres` | - | ถ้าเป็นเครื่องส่วนตัวที่ยังไม่มีข้อมูลสำคัญ วิธีที่ง่ายที่สุดคือถอนการติดตั้ง PostgreSQL แล้วติดตั้งใหม่ (ลบโฟลเดอร์ `data` ด้วย) หรือเปลี่ยนไปใช้วิธี A |

### Visual Studio / Build

| อาการ / ข้อความ error | สาเหตุ | วิธีแก้ |
|---|---|---|
| `The current .NET SDK does not support targeting .NET 10.0` | ไม่มี .NET 10 SDK | ติดตั้งตามข้อ 1.1 แล้วปิด-เปิด Visual Studio ใหม่ |
| เปิดไฟล์ `.slnx` ไม่ได้ | Visual Studio รุ่นเก่า | อัปเดต Visual Studio (Help → Check for Updates) |
| NuGet restore ไม่ผ่าน (`Unable to load the service index`) | ไม่มีอินเทอร์เน็ต / proxy | ต่ออินเทอร์เน็ตแล้ว Build ใหม่ ถ้ายังไม่ได้ให้รัน `dotnet nuget locals all --clear` |
| Build error `The process cannot access the file ... because it is being used by another process` | API หรือ Client ยังเปิดค้างอยู่ | กด Stop (Shift+F5) ปิดหน้าต่าง console ของ API แล้วค่อย Build ใหม่ ถ้ายังติดให้ปิดโปรเซส `GameStore.Api.exe` ใน Task Manager |
| กด F5 แล้วเปิดแค่ API หรือแค่ Client | เลือกโปรไฟล์ไม่ถูก | เลือกโปรไฟล์ที่ปุ่ม ▶ Start ตามข้อ 3.2 (Docker) หรือ 4.4 (ไม่ใช้ Docker) |
| เปิดฟอร์มใน Designer แล้วขึ้น error | ยังไม่ได้ build | Build Solution ก่อน แล้วปิด-เปิดหน้า Designer ใหม่ |

### Run โปรแกรม

| อาการ / ข้อความ error | สาเหตุ | วิธีแก้ |
|---|---|---|
| Client ขึ้น "เชื่อมต่อ server ไม่ได้" | API ยังไม่ run / port ไม่ตรง | วิธี A: `docker compose ps` ต้องเห็น `api` สถานะ Up / วิธี B: หน้าต่าง console ของ API ต้องขึ้น `Now listening on: http://localhost:5080` และ `BaseUri` ใน Client ต้องตรงกัน (ข้อ 7.3) |
| API ขึ้น `Failed to bind to address http://127.0.0.1:5080: address already in use` | มี API ตัวเก่าเปิดค้าง, API ใน Docker เปิดอยู่ หรือโปรแกรมอื่นใช้ port นี้ | `docker compose stop api`, ปิด `GameStore.Api.exe` ใน Task Manager หรือเปลี่ยน port ตามข้อ 7.2 + 7.3 |
| Client ขึ้น `appsettings.json was not found` | ไฟล์ไม่ถูก copy ไปที่ `bin` | ตรวจว่าใน Properties ของ `appsettings.json` ตั้ง **Copy to Output Directory = Copy always** แล้ว build ใหม่ |
| ภาษาไทยเป็นสี่เหลี่ยม | ไม่มีฟอนต์ Leelawadee UI | Windows 10/11 มีฟอนต์นี้อยู่แล้ว ถ้าใช้ Windows รุ่นเก่าให้ติดตั้ง Thai language pack |
| upload รูปแล้วขึ้น "รองรับเฉพาะไฟล์รูป PNG หรือ JPEG เท่านั้น" | ไฟล์เป็น WebP/HEIC/GIF แม้จะตั้งชื่อเป็น .png | เปิดรูปด้วยโปรแกรม Paint แล้ว Save as → PNG |
| upload รูปแล้วขึ้นว่าเกิน 2 MB | รูปใหญ่เกินไป | ใช้ Paint → Resize ให้กว้างประมาณ 1280 px แล้วบันทึกใหม่ |
| login `dev1` ไม่ได้ ("ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง") | database ไม่ได้สร้างจากไฟล์ SQL ชุดปัจจุบัน | Reset ข้อมูลตามข้อ 10.1 |
| หน้าร้านไม่แสดงรูปปก แต่ upload สำเร็จ | รูปถูก cache ไว้ | กดเมนูร้านค้าใหม่ หรือออกจากระบบแล้วเข้าใหม่ |

### ดู log ของ API

- **วิธี A**: `docker compose logs -f api`
- **วิธี B**: หน้าต่าง console ของ `GameStore.Api`

log แสดงทุก request และ **SQL ที่ EF สร้างจาก LINQ** (ดีมากสำหรับใช้ debug) ถ้ามี error 500 ให้ดูข้อความที่ขึ้นต้นด้วย `fail:`
