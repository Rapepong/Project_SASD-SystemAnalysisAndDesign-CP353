# Online Game Store (OGS)

โปรเจกต์วิชา **CP353 System Analysis and Design** (มศว, ภาคเรียนที่ 1/2026) — **โจทย์ B : Online Game Store**

ร้านขายเกมออนไลน์แบบ Steam/GOG
- **ลูกค้า (Customer)** ค้นหาเกมตามชื่อหรือ genre ใส่ตะกร้า ชำระเงินผ่าน**ธนาคารจำลอง** มี **Game List** ของตัวเอง และขอคืนเงินได้
- **นักพัฒนาเกม (Developer)** สร้างเกมใหม่ ตั้งราคา เปิด-ปิดการขาย ดูยอดขาย และ**ใส่รูปปกเกม** ซึ่งรูปจะถูก**เก็บใน PostgreSQL** (type `bytea`)

![หน้าร้านค้า](docs/screenshots/2_store.png)

| หน้าจัดการเกม (Developer) | สร้าง/แก้ไขเกม + ใส่รูปปก |
|---|---|
| ![จัดการเกม](docs/screenshots/10_developer.png) | ![แก้ไขเกม](docs/screenshots/12_game_editor_edit.png) |

## Technology (ตามที่วิชากำหนด)

| Layer | Technology | Project |
|---|---|---|
| Presentation Layer | **C# WinForms** (.NET 10) + HttpClient | `GameStore.Client` |
| Domain Layer | **ASP.NET Core 10 (REST API)** | `GameStore.Api` |
| Data Access Layer | **Entity Framework Core 10** (Npgsql) | `GameStore.DataAccess` |
| Database | **PostgreSQL 18** | `database/*.sql` |

## วิธีติดตั้งและ Run

> 📘 **คู่มือติดตั้งและใช้งานแบบละเอียดทีละขั้น (เริ่มจากเครื่องที่ยังไม่มีอะไรเลย) อยู่ที่ [SETUP.md](SETUP.md)**

สรุปสั้น ๆ สำหรับคนที่มีเครื่องมือครบแล้ว (เลือกวิธีเดียว)

### วิธี A: Docker (แนะนำ) — ต้องมี Visual Studio + Docker Desktop

1. เปิด **Docker Desktop** รอจนขึ้น *Engine running*
2. ที่โฟลเดอร์โปรเจกต์ รัน

   ```powershell
   docker compose up -d --build
   ```

   ได้ PostgreSQL (สร้างตาราง + ข้อมูลทดสอบให้อัตโนมัติ) และ API ที่ `http://localhost:5080`
3. **Visual Studio** → เปิด `GameStore.slnx` → เลือกโปรไฟล์ **`Client only (API in Docker)`** ที่ปุ่ม ▶ Start → กด **F5**

Reset ข้อมูล: `docker compose down -v` แล้ว `docker compose up -d` · ปิด: `docker compose down`

### วิธี B: PostgreSQL + pgAdmin ในเครื่อง

1. **pgAdmin4** → Query Tool ของ DB `postgres` → รัน [`database/1_create_database.sql`](database/1_create_database.sql) **ทีละคำสั่ง**
2. **pgAdmin4** → Query Tool ของ DB `gamestore` → รัน [`database/2_create_tables.sql`](database/2_create_tables.sql) **ทั้งไฟล์** (รันซ้ำ = reset ข้อมูล)
3. **Visual Studio** → เปิด `GameStore.slnx` → เลือกโปรไฟล์ **`API + Client`** ที่ปุ่ม ▶ Start → กด **F5**

## บัญชีทดสอบ

| Username | Password | ประเภท | สถานะเริ่มต้น |
|---|---|---|---|
| `player1` | `pass1234` | Customer | มี 4 เกมใน Game List (ทดสอบกฎคืนเงินได้ครบทุกกรณี), มี 1 เกมในตะกร้า |
| `player2` | `pass1234` | Customer | Game List ว่าง, ในตะกร้ามีเกมราคา ฿1,590 |
| `dev1` | `pass1234` | **Developer** (Ironclad Games) | เป็นเจ้าของเกม *Kingdoms of Ash* และ *Tactics Arena* (ยังไม่มีรูปปก) |

| บัญชีธนาคาร (จำลอง) | ยอดเงิน | ใช้ทดสอบ |
|---|---|---|
| `111-1-11111-1` | 5,000 | ซื้อสำเร็จ |
| `222-2-22222-2` | 300 | **เงินไม่พอ** → HTTP 402 |
| `999-9-99999-9` | 100,000 | บัญชีเงินเยอะ |

รูปปกตัวอย่างสำหรับทดลอง upload อยู่ใน [`docs/sample-covers/`](docs/sample-covers) (`pixel-raiders.png`, `lotus-temple.jpg`)

### สถานการณ์สาธิต (Demo Script)

**ฝั่งนักพัฒนาเกม**
1. login `dev1` → เมนู **จัดการเกม** → **สร้างเกมใหม่** → ชื่อ `Pixel Raiders`, ราคา 249, เลือก Action + Indie
2. กด **เลือกรูปปก...** → เลือก `docs/sample-covers/pixel-raiders.png` → **บันทึก** (รูปถูกเก็บลง table `game_images`)
3. เลือก *Tactics Arena* → **แก้ไขเกม / เปลี่ยนรูปปก** → ใส่รูป `lotus-temple.jpg` และลองเอา "วางขายในร้าน" ออก → เกมหายจากหน้าร้าน
4. ออกจากระบบ แล้ว login `player1` → หน้าร้านจะเห็น *Pixel Raiders* พร้อมรูปปกจริง

**ฝั่งลูกค้า**
1. login `player2` → ตะกร้า → ชำระเงินด้วยบัญชี `222-2-22222-2` → **ถูกปฏิเสธเพราะเงินไม่พอ** (ไม่มี order เกิดขึ้น ตะกร้ายังอยู่ครบ)
2. เปลี่ยนเป็นบัญชี `999-9-99999-9` → ชำระสำเร็จ → เกมเข้า Game List
3. login `player1` → Game List: มีเกม 4 แบบที่สิทธิ์คืนเงินต่างกัน
   - *Farmstead Days* คืนเงินได้
   - *Kingdoms of Ash* เล่นไปแล้ว 5 ชม. จึงคืนไม่ได้
   - *Block Logic*, *Dungeon Delvers* ซื้อมาเกิน 14 วัน จึงคืนไม่ได้
4. กด "เล่น" ที่ Farmstead Days 3 ครั้ง (เวลาเล่นรวมครบ 2 ชม.) จะเห็นว่าสิทธิ์คืนเงินหายไป
5. กลับไปที่บัญชี `dev1` → **จัดการเกม** → จะเห็นยอดขายและรายได้ของ *Kingdoms of Ash*

## โครงสร้าง Project

```
Project SASD/
├── GameStore.slnx                 เปิดไฟล์นี้ใน Visual Studio
├── GameStore.slnLaunch            โปรไฟล์ F5 ที่แชร์กัน (API + Client / Client only / DB in Docker)
├── README.md / SETUP.md           ภาพรวม / คู่มือติดตั้งและใช้งานละเอียด
├── docker-compose.yml             เปิด PostgreSQL + API ด้วย Docker
├── docker/initdb/init.sql         สร้าง role + รัน 2_create_tables.sql ตอน database ใน Docker ยังว่าง
├── database/
│   ├── 1_create_database.sql      สร้าง ROLE + DATABASE
│   ├── 2_create_tables.sql        สร้าง TABLE + test data (รันซ้ำเพื่อ reset ได้)
│   └── gamestore.dbml             ER diagram สำหรับ dbdiagram.io
│
├── GameStore.Client/              ── Presentation Layer (Client Tier) ──
│   ├── Forms/                     Login, Main, GameDetail, Checkout, Refund, GameEditor (สร้าง/แก้เกม + รูปปก)
│   ├── UI/                        Theme, GameCard, CoverPainter, GameImageCache
│   ├── Services/                  RestUtil (HttpClient), StoreApi (ทุก end point), MyConfig, Session
│   └── appsettings.json           BaseUri ของ API
│
├── GameStore.Contracts/           DTO (รูปแบบ JSON) ที่ใช้ร่วมกันระหว่าง Client กับ API
│
├── GameStore.Api/                 ── Domain Layer (Server Tier) ──
│   ├── Controllers/               REST end points (บาง ๆ ส่งต่อให้ Service)
│   ├── Domain/Services/           Business logic: Account, Catalog, Cart, Purchase, Library, Refund, DeveloperGame
│   ├── Domain/Rules/              RefundPolicy, PasswordHasher, ImageRules (pure functions)
│   ├── Domain/DomainException.cs  ความผิดพลาดทาง business
│   ├── ErrorHandling/             แปลง DomainException → HTTP status code
│   ├── Program.cs                 ตั้งค่า DI, EF, OpenAPI
│   ├── Dockerfile                 build API เป็น Docker image
│   ├── appsettings.json           connection string (อยู่ฝั่ง server เท่านั้น)
│   └── GameStore.Api.http         ทดสอบ API ใน Visual Studio
│
├── GameStore.DataAccess/          ── Data Access Layer ──
│   ├── Models/                    Entity classes จากการ scaffold + Model.cs (constructors)
│   ├── GameStoreContext.cs        DbContext จากการ scaffold
│   ├── GameStoreContext.Custom.cs ส่วนที่เขียนเพิ่ม (connection string, snake_case)
│   └── Gateways/                  IBankGateway + SimulatedBankGateway (ธนาคารจำลอง)
│
├── GameStore.Tests/               Unit tests (xUnit)
│
└── docs/                          เอกสาร, diagrams, ภาพหน้าจอ, รูปปกตัวอย่าง
```

## เอกสารการออกแบบ

| เอกสาร | เนื้อหา |
|---|---|
| [SETUP.md](SETUP.md) | **คู่มือติดตั้งทุกอย่างตั้งแต่เครื่องเปล่า** + แก้ปัญหาที่พบบ่อย |
| [docs/01-use-cases.md](docs/01-use-cases.md) | Requirements, Actors, **Use Case Diagram**, Use Case Descriptions (Kite / Sea level), Business Rules |
| [docs/02-architecture.md](docs/02-architecture.md) | Architectural Decisions 4 ข้อ, 3 Layer กับ 3 Tier, **C4 Model ครบ 4 ระดับ**, เส้นทางของรูปปก, Sequence Diagram |
| [docs/03-database.md](docs/03-database.md) | **ER Diagram**, การออกแบบตาราง, การเก็บรูปเป็น `bytea`, EF Scaffolding, LINQ ที่ใช้ |
| [docs/04-rest-api.md](docs/04-rest-api.md) | **REST API Design**, end points ทั้งหมด (รวมของ Developer และ upload รูป), status codes |
| [docs/05-ai-usage.md](docs/05-ai-usage.md) | การใช้ AI และผลลัพธ์ (ฉบับร่าง ให้กลุ่มทบทวน) |

ไฟล์ต้นฉบับของ diagram:

| Diagram | ไฟล์ต้นฉบับ (เครื่องมือของวิชา) | ภาพ (`docs/diagrams/png/`) |
|---|---|---|
| C4 Context / Container / Component | [docs/c4/workspace.dsl](docs/c4/workspace.dsl) → playground.structurizr.com | `c4-1-context`, `c4-2-container`, `c4-3-component` |
| C4 Code (Class Diagram) | [docs/uml/code-diagram.puml](docs/uml/code-diagram.puml) → PlantUML | `c4-4-code` |
| Use Case Diagram | [docs/uml/use-case.puml](docs/uml/use-case.puml) → PlantUML | `use-case` |
| ER Diagram | [database/gamestore.dbml](database/gamestore.dbml) → dbdiagram.io | `er-diagram` |
| Sequence Diagram (Checkout) | Mermaid ใน [docs/02-architecture.md](docs/02-architecture.md) | `sequence-checkout` |
| Domain Model (Class) | Mermaid ใน [docs/03-database.md](docs/03-database.md) | `domain-model` |

> ภาพ PNG ทั้งหมด (ความละเอียด 2x ใส่ Word ได้เลย) สร้างจากสคริปต์ [`docs/diagrams/source/`](docs/diagrams/source) ถ้าแก้ diagram ให้แก้ในสคริปต์แล้วรันใหม่ (ดู SETUP.md ข้อ 10.3)
> ไฟล์ `workspace.dsl` และ `.puml` ยังไม่ได้ทดสอบด้วยเครื่องมือจริง ควรวางใน playground/PlantUML ดูก่อนส่ง 1 ครั้ง

## Tests

```bash
dotnet test
```

มี 19 unit tests สำหรับกฎการคืนเงิน (`RefundPolicy`), การ hash รหัสผ่าน (`PasswordHasher`) และกฎรูปปก (`ImageRules`)

## หมายเหตุ

- รหัสผ่าน database (`GameStore01f2e2fa`) อยู่ใน `appsettings.json` เพื่อให้ run ได้ง่ายตามแบบในวิชา ถ้าเป็นระบบจริงควรเก็บใน environment variable หรือ user-secrets
- ยังไม่มี authentication token (ดูข้อจำกัดใน [docs/04-rest-api.md](docs/04-rest-api.md))
