"""
สร้างภาพ diagram (SVG) ทั้งหมดของโปรเจกต์ Online Game Store

วิธีใช้ (ต้องมี Python 3):
    python docs/diagrams/source/generate_diagrams.py docs/diagrams

ถ้าต้องการไฟล์ PNG (สำหรับใส่ Word) ให้รัน export_png.ps1 ต่อ (ใช้ Microsoft Edge แปลง SVG เป็น PNG)

ไฟล์ต้นฉบับ "ทางการ" ที่ใช้กับเครื่องมือของวิชาอยู่ที่ docs/c4/workspace.dsl, docs/uml/*.puml, database/gamestore.dbml
ไฟล์นี้วาดภาพแบบเดียวกันด้วยมือ เพื่อให้ได้ภาพที่อ่านง่าย มีภาษาไทย และไม่ต้องต่ออินเทอร์เน็ต
"""
import math
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
FONT = "Leelawadee UI, Segoe UI, Tahoma, sans-serif"

C_PERSON = "#08427b"
C_SYSTEM = "#1168bd"
C_CONTAINER = "#438dd5"
C_COMPONENT = "#85bbf0"
C_EXTERNAL = "#999999"
C_LINE = "#707070"
C_TEXT = "#333333"
C_DEV = "#2f855a"   # สีของส่วนที่เพิ่มมาสำหรับนักพัฒนาเกม


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def doc(w, h, body):
    defs = f"""<defs>
  <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse">
    <path d="M0,0 L10,5 L0,10 z" fill="{C_LINE}"/></marker>
  <marker id="open" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="10" markerHeight="10" orient="auto-start-reverse">
    <path d="M0,0 L10,5 L0,10" fill="none" stroke="{C_LINE}" stroke-width="1.5"/></marker>
  <marker id="hollow" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="13" markerHeight="13" orient="auto-start-reverse">
    <path d="M0,0 L12,6 L0,12 z" fill="#ffffff" stroke="{C_LINE}" stroke-width="1.2"/></marker>
</defs>"""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="{FONT}">\n{defs}\n<rect width="{w}" height="{h}" fill="#ffffff"/>\n{body}\n</svg>\n')


def text(x, y, s, size=13, weight="normal", fill=C_TEXT, anchor="middle", style="normal"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" font-style="{style}">{esc(s)}</text>')


def lines_text(cx, y, lines, fill="#ffffff"):
    out = []
    for s, size, weight in lines:
        y += size + 4
        out.append(text(cx, y, s, size, weight, fill))
    return "\n".join(out)


def title(x, y, s, sub=None):
    out = [text(x, y, s, 20, "bold", "#111111", "start")]
    if sub:
        out.append(text(x, y + 22, sub, 13, "normal", "#666666", "start"))
    return "\n".join(out)


def shade(hex_color):
    r, g, b = int(hex_color[1:3], 16), int(hex_color[3:5], 16), int(hex_color[5:7], 16)
    return "#%02x%02x%02x" % (int(r * 0.75), int(g * 0.75), int(b * 0.75))


def c4_box(x, y, w, h, color, name, kind, desc_lines, fg="#ffffff", rx=10, dashed=False, stroke=None):
    if dashed:
        border = ' stroke="#555" stroke-dasharray="6 4" stroke-width="1.5"'
    else:
        border = f' stroke="{stroke or shade(color)}" stroke-width="{2.5 if stroke else 1.5}"'
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{color}"{border}/>']
    total = 18 + 4 + 13 + 4 + 8 + len(desc_lines) * 17
    ty = y + (h - total) / 2 - 2
    out.append(lines_text(x + w / 2, ty, [(name, 16, "bold"), (kind, 12, "normal")], fg))
    dy = ty + 18 + 4 + 13 + 4 + 8
    for d in desc_lines:
        dy += 17
        out.append(text(x + w / 2, dy, d, 12.5, "normal", fg))
    return "\n".join(out)


def person(cx, top, w, h, name, desc_lines, color=C_PERSON):
    r = 32
    out = [f'<circle cx="{cx}" cy="{top + r}" r="{r}" fill="{color}" stroke="{shade(color)}" stroke-width="1.5"/>']
    out.append(c4_box(cx - w / 2, top + 2 * r - 8, w, h, color, name, "[Person]", desc_lines, rx=28))
    return "\n".join(out)


def cylinder(x, y, w, h, color, name, kind, desc_lines):
    ry = 14
    out = [f'<path d="M{x},{y + ry} L{x},{y + h - ry} A{w / 2},{ry} 0 0 0 {x + w},{y + h - ry} '
           f'L{x + w},{y + ry} A{w / 2},{ry} 0 0 0 {x},{y + ry} Z" fill="{color}" stroke="{shade(color)}" stroke-width="1.5"/>',
           f'<ellipse cx="{x + w / 2}" cy="{y + ry}" rx="{w / 2}" ry="{ry}" fill="{color}" stroke="{shade(color)}" stroke-width="1.5"/>']
    total = 18 + 4 + 13 + 4 + 8 + len(desc_lines) * 17
    ty = y + ry + (h - ry - total) / 2 - 2
    out.append(lines_text(x + w / 2, ty, [(name, 16, "bold"), (kind, 12, "normal")]))
    dy = ty + 18 + 4 + 13 + 4 + 8
    for d in desc_lines:
        dy += 17
        out.append(text(x + w / 2, dy, d, 12.5, "normal", "#ffffff"))
    return "\n".join(out)


def window_box(x, y, w, h, color, name, kind, desc_lines):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{color}" stroke="{shade(color)}" stroke-width="1.5"/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="20" rx="6" fill="{shade(color)}"/>',
           f'<rect x="{x}" y="{y + 12}" width="{w}" height="8" fill="{shade(color)}"/>']
    for i in range(3):
        out.append(f'<circle cx="{x + 14 + i * 14}" cy="{y + 10}" r="4" fill="#ffffff" opacity="0.8"/>')
    inner = c4_box(x, y + 20, w, h - 20, color, name, kind, desc_lines, rx=0)
    out.append(inner.split("\n", 1)[1])
    return "\n".join(out)


def arrow(points, label=None, lx=None, ly=None, tech=None, dashed=True, marker="arrow", anchor="middle", color=C_LINE):
    pts = " ".join(f"{x},{y}" for x, y in points)
    dash = ' stroke-dasharray="7 5"' if dashed else ""
    out = [f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="1.6"{dash} marker-end="url(#{marker})"/>']
    if label:
        if lx is None:
            (x1, y1), (x2, y2) = points[0], points[-1]
            lx, ly = (x1 + x2) / 2, (y1 + y2) / 2 - 6
        out.append(text(lx, ly, label, 12.5, "normal", "#444444", anchor))
        if tech:
            out.append(text(lx, ly + 16, f"[{tech}]", 11.5, "normal", "#777777", anchor))
    return "\n".join(out)


def boundary(x, y, w, h, name, kind):
    return "\n".join([
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" stroke="#8a8a8a" stroke-width="1.5" stroke-dasharray="10 6"/>',
        text(x + 14, y + h - 30, name, 15, "bold", "#555555", "start"),
        text(x + 14, y + h - 12, kind, 12, "normal", "#777777", "start"),
    ])


def legend(x, y, items):
    out = [f'<rect x="{x}" y="{y}" width="{len(items) * 150 + 20}" height="78" rx="6" fill="#fafafa" stroke="#cccccc"/>',
           text(x + 12, y + 18, "Legend (ความหมายของสัญลักษณ์)", 12, "bold", "#555555", "start")]
    cx = x + 20
    for kind, label in items:
        if kind == "arrow":
            out.append(f'<line x1="{cx}" y1="{y + 42}" x2="{cx + 120}" y2="{y + 42}" stroke="{C_LINE}" stroke-width="1.6" stroke-dasharray="7 5" marker-end="url(#arrow)"/>')
        elif kind == "boundary":
            out.append(f'<rect x="{cx}" y="{y + 28}" width="120" height="28" rx="4" fill="none" stroke="#8a8a8a" stroke-dasharray="8 5" stroke-width="1.5"/>')
        elif kind == "db":
            out.append(f'<rect x="{cx + 30}" y="{y + 30}" width="60" height="26" fill="{C_CONTAINER}"/>'
                       f'<ellipse cx="{cx + 60}" cy="{y + 30}" rx="30" ry="6" fill="{C_CONTAINER}" stroke="{shade(C_CONTAINER)}"/>'
                       f'<ellipse cx="{cx + 60}" cy="{y + 56}" rx="30" ry="6" fill="{C_CONTAINER}"/>')
        elif kind == "new":
            out.append(f'<rect x="{cx}" y="{y + 28}" width="120" height="28" rx="4" fill="{C_COMPONENT}" stroke="{C_DEV}" stroke-width="2.5"/>')
        else:
            color = {"person": C_PERSON, "system": C_SYSTEM, "container": C_CONTAINER,
                     "component": C_COMPONENT, "external": C_EXTERNAL}[kind]
            rx = 13 if kind == "person" else 4
            out.append(f'<rect x="{cx}" y="{y + 28}" width="120" height="28" rx="{rx}" fill="{color}"/>')
        out.append(text(cx + 60, y + 72, label, 11.5, "normal", "#444444"))
        cx += 150
    return "\n".join(out)


# =====================================================================
# 1) Use Case Diagram
# =====================================================================
def stick(cx, top, label_lines):
    out = [f'<circle cx="{cx}" cy="{top + 16}" r="16" fill="#ffffff" stroke="#222" stroke-width="2"/>',
           f'<line x1="{cx}" y1="{top + 32}" x2="{cx}" y2="{top + 80}" stroke="#222" stroke-width="2"/>',
           f'<line x1="{cx - 28}" y1="{top + 48}" x2="{cx + 28}" y2="{top + 48}" stroke="#222" stroke-width="2"/>',
           f'<line x1="{cx}" y1="{top + 80}" x2="{cx - 22}" y2="{top + 116}" stroke="#222" stroke-width="2"/>',
           f'<line x1="{cx}" y1="{top + 80}" x2="{cx + 22}" y2="{top + 116}" stroke="#222" stroke-width="2"/>']
    y = top + 136
    for s, w in label_lines:
        out.append(text(cx, y, s, 14, w, "#222222"))
        y += 18
    return "\n".join(out)


def use_case_diagram():
    W, H = 1060, 1140
    b = [title(30, 40, "Use Case Diagram : Online Game Store (OGS)",
               "Actors: Customer (ลูกค้า), Developer (นักพัฒนาเกม), Bank (ธนาคาร - จำลอง)")]
    bx, by, bw, bh = 260, 80, 540, 1030
    b.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#f7fbff" stroke="#1168bd" stroke-width="2"/>')
    b.append(text(bx + bw / 2, by + 26, "Online Game Store (OGS)", 16, "bold", "#1168bd"))

    cx = bx + bw / 2
    b.append(f'<ellipse cx="{cx}" cy="{by + 82}" rx="190" ry="34" fill="#fff8e1" stroke="#c99a00" stroke-width="1.8" stroke-dasharray="6 4"/>')
    b.append(text(cx, by + 78, "ซื้อเกมออนไลน์ (Buy Games Online)", 14, "bold", "#5d4500"))
    b.append(text(cx, by + 96, "«kite level»", 12, "normal", "#8a6d00"))

    customer_cases = [("สมัครสมาชิก", "Register"), ("เข้าสู่ระบบ", "Login"), ("ค้นหาเกม (ชื่อ / genre)", "Search Games"),
                      ("ดูรายละเอียดเกม", "View Game Detail"), ("เพิ่มเกมลงตะกร้า", "Add to Cart"),
                      ("นำเกมออกจากตะกร้า", "Remove from Cart"), ("ชำระเงิน", "Checkout"), ("ดู Game List", "View Game List"),
                      ("เล่นเกม (จำลอง)", "Play Game"), ("ขอคืนเงิน", "Request Refund"), ("ดูประวัติการซื้อ / คืนเงิน", "View History")]
    developer_cases = [("สร้างเกมใหม่", "Create Game"), ("แก้ไขเกม / เปิด-ปิดการขาย", "Edit Game"),
                       ("ใส่รูปปกเกม", "Upload Cover Image"), ("ดูเกมของฉันและยอดขาย", "View My Games & Sales")]
    rx, ry = 150, 24
    ys = []
    for i, (th, en) in enumerate(customer_cases + developer_cases):
        y = by + 160 + i * 56
        ys.append(y)
        is_dev = i >= len(customer_cases)
        stroke = C_DEV if is_dev else "#1168bd"
        fill = "#f0fff4" if is_dev else "#ffffff"
        b.append(f'<ellipse cx="{cx}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
        b.append(text(cx, y - 2, th, 13.5, "bold", "#1b3a5c"))
        b.append(text(cx, y + 14, f"({en})", 11.5, "normal", "#557"))

    # Customer
    ax, aty = 110, 300
    b.append(stick(ax, aty, [("Customer", "bold"), ("(ลูกค้า)", "normal")]))
    for y in ys[:len(customer_cases)] + [by + 82]:
        ex = cx - (rx if y != by + 82 else 190)
        b.append(f'<line x1="{ax + 30}" y1="{aty + 48}" x2="{ex}" y2="{y}" stroke="#555" stroke-width="1.2"/>')

    # Developer (generalization -> Customer: นักพัฒนาทำได้ทุกอย่างที่ลูกค้าทำได้)
    dty = 820
    b.append(stick(ax, dty, [("Developer", "bold"), ("(นักพัฒนาเกม)", "normal")]))
    b.append(arrow([(ax, dty - 4), (ax, aty + 168)], None, dashed=False, marker="hollow"))
    b.append(text(ax + 10, (dty + aty + 160) / 2, "ทำได้ทุกอย่าง", 12, "normal", "#666", "start"))
    b.append(text(ax + 10, (dty + aty + 160) / 2 + 16, "แบบ Customer", 12, "normal", "#666", "start"))
    for y in ys[len(customer_cases):]:
        b.append(f'<line x1="{ax + 30}" y1="{dty + 48}" x2="{cx - rx}" y2="{y}" stroke="{C_DEV}" stroke-width="1.3"/>')

    # Bank
    bkx = 950
    b.append(stick(bkx, aty + 60, [("Bank", "bold"), ("(ธนาคาร)", "normal"), ("«simulated»", "normal")]))
    for idx in (6, 9):
        b.append(f'<line x1="{cx + rx}" y1="{ys[idx]}" x2="{bkx - 30}" y2="{aty + 108}" stroke="#555" stroke-width="1.2"/>')
    b.append(text(bkx, aty + 262, "(ตัดเงิน / คืนเงิน)", 12, "normal", "#666"))
    return doc(W, H, "\n".join(b))


# =====================================================================
# 2) C4 System Context
# =====================================================================
def context_diagram():
    W, H = 1180, 680
    b = [title(30, 40, "[System Context] Online Game Store (OGS)",
               "ภาพรวม: ใครใช้ระบบ และระบบติดต่อกับระบบภายนอกใดบ้าง")]
    b.append(person(170, 80, 250, 140, "Customer (ลูกค้า)", ["ผู้เลือกซื้อเกม เล่นเกมจาก", "Game List และขอคืนเงินได้"]))
    b.append(person(170, 340, 250, 140, "Developer (นักพัฒนาเกม)", ["ลงขายเกมใหม่ ตั้งราคา", "ใส่รูปปก และดูยอดขาย"], color="#1e5f3a"))
    b.append(c4_box(450, 200, 290, 190, C_SYSTEM, "Online Game Store (OGS)", "[Software System]",
                    ["ร้านขายเกมออนไลน์: ค้นหาเกม", "ตะกร้า ชำระเงิน Game List", "คืนเงิน และระบบลงขายเกม"]))
    b.append(c4_box(860, 210, 280, 170, C_EXTERNAL, "Bank System (ธนาคาร)", "[Software System - External]",
                    ["ตัดเงินและคืนเงิน", "*จำลอง ไม่ได้เชื่อมต่อ", "ธนาคารจริง"], dashed=True))
    b.append(arrow([(295, 210), (446, 250)], "ค้นหา ซื้อ เล่น และ", 360, 196))
    b.append(text(360, 212, "ขอคืนเงินเกม โดยใช้", 12.5, "normal", "#444"))
    b.append(arrow([(295, 470), (446, 345)], "สร้างเกม ตั้งราคา และ", 385, 462, anchor="start"))
    b.append(text(385, 478, "ใส่รูปปกเกม โดยใช้", 12.5, "normal", "#444", "start"))
    b.append(arrow([(740, 295), (856, 295)], "ส่งคำขอตัดเงิน /", 798, 258))
    b.append(text(798, 274, "คืนเงินไปยัง", 12.5, "normal", "#444"))
    b.append(legend(30, 580, [("person", "Person"), ("system", "Software System"),
                              ("external", "External System"), ("arrow", "Relationship")]))
    return doc(W, H, "\n".join(b))


# =====================================================================
# 3) C4 Container (3-Tier)
# =====================================================================
def container_diagram():
    W, H = 1380, 800
    b = [title(30, 40, "[Container] Online Game Store (OGS) - 3 Tier Architecture",
               "แต่ละ container คือ deployable unit (process) แยกกัน")]
    b.append(person(125, 110, 210, 120, "Customer (ลูกค้า)", ["ซื้อเกม / ขอคืนเงิน"]))
    b.append(person(125, 350, 210, 120, "Developer", ["ลงขายเกม / ใส่รูปปก"], color="#1e5f3a"))
    b.append(boundary(300, 90, 1050, 520, "Online Game Store (OGS)", "[Software System]"))

    tiers = [(330, "Client Tier"), (705, "Server Tier (Application Server)"), (1060, "Database Tier")]
    for x, t in tiers:
        b.append(text(x + 130, 150, t, 14, "bold", "#1168bd"))
    b.append(window_box(330, 190, 260, 210, C_CONTAINER, "Game Store Client", "[Container: C# WinForms, .NET 10]",
                        ["หน้าจอให้ลูกค้าและนักพัฒนาใช้งาน", "เรียก REST API ด้วย HttpClient"]))
    b.append(c4_box(705, 190, 270, 210, C_CONTAINER, "Game Store API", "[Container: ASP.NET Core 10 Web API]",
                    ["Business Logic ทั้งหมด", "+ Data Access (Entity Framework)", "เปิดให้เรียกผ่าน REST API"]))
    b.append(cylinder(1070, 180, 240, 230, C_CONTAINER, "Database", "[Container: PostgreSQL 18]",
                      ["users, games, genres, cart,", "orders, Game List, refunds", "+ รูปปกเกม (bytea)"]))
    b.append(text(460, 430, "Presentation Layer", 13, "bold", "#08427b"))
    b.append(text(840, 430, "Domain Layer + Data Access Layer", 13, "bold", "#08427b"))
    b.append(text(1190, 430, "Data Source", 13, "bold", "#08427b"))

    b.append(arrow([(230, 200), (326, 250)], "ใช้งาน", 262, 205))
    b.append(arrow([(230, 440), (326, 360)], "ใช้งาน", 248, 462, anchor="start"))
    b.append(arrow([(590, 285), (701, 285)], "เรียก REST API", 646, 270))
    b.append(text(646, 306, "[JSON/HTTP]", 11.5, "normal", "#777"))
    b.append(text(646, 322, "รูป: multipart", 11.5, "normal", "#777"))
    b.append(arrow([(975, 285), (1066, 285)], "อ่าน/เขียน", 1020, 270))
    b.append(text(1020, 306, "[EF Core,", 11.5, "normal", "#777"))
    b.append(text(1020, 322, "SQL/TCP]", 11.5, "normal", "#777"))

    b.append(c4_box(705, 650, 270, 120, C_EXTERNAL, "Bank System (ธนาคาร)", "[Software System - External]",
                    ["*จำลองโดย SimulatedBankGateway"], dashed=True))
    b.append(arrow([(840, 400), (840, 646)], "ส่งคำขอตัดเงิน/คืนเงินไปยัง", 850, 500, "IBankGateway", anchor="start"))
    b.append(text(330, 490, "ข้อดีของ 3-Tier (ชีต 10):", 13, "bold", "#333", "start"))
    b.append(text(330, 510, "• connection string อยู่ที่ Server เท่านั้น ไม่หลุดไปที่ Client", 12.5, "normal", "#444", "start"))
    b.append(text(330, 528, "• ตรวจรหัสผ่าน / กฎคืนเงิน / กฎรูปภาพ อยู่ใน Server: client ข้ามกฎไม่ได้", 12.5, "normal", "#444", "start"))
    b.append(text(330, 546, "• รองรับผู้ใช้หลายคนพร้อมกัน", 12.5, "normal", "#444", "start"))
    b.append(legend(30, 690, [("person", "Person"), ("container", "Container"), ("db", "Database"),
                              ("boundary", "System Boundary")]))
    return doc(W, H, "\n".join(b))


# =====================================================================
# 4) C4 Component (Game Store API)
# =====================================================================
def comp(x, y, w, h, name, tech, desc, new=False):
    return c4_box(x, y, w, h, C_COMPONENT, name, f"[Component: {tech}]", desc, fg="#0b2540",
                  stroke=C_DEV if new else None)


def component_diagram():
    W, H = 1560, 1080
    b = [title(30, 40, "[Component] Game Store API",
               "ส่วนประกอบภายใน container Game Store API แบ่งตาม 3 Layer  (กรอบเขียว = ส่วนของนักพัฒนาเกม)")]
    b.append(window_box(650, 70, 260, 100, C_CONTAINER, "Game Store Client", "[Container: WinForms]", []))
    b.append(boundary(30, 200, 1500, 690, "Game Store API", "[Container: ASP.NET Core 10]"))

    xs = [50, 260, 470, 680, 890, 1100, 1310]
    cw = 190
    ctrls = [("UsersController", ["/users", "/users:login"]),
             ("CatalogController", ["/games?search=&genreId=", "/genres, /games/{id}/image"]),
             ("CartController", ["/users/{id}/cart", "/items"]), ("OrdersController", ["/users/{id}/orders"]),
             ("LibraryController", ["/users/{id}/library", "/{gameId}:play"]), ("RefundsController", ["/users/{id}/refunds"]),
             ("DevelopersController", ["/developers/{id}/games", "/{gameId}/image"])]
    svcs = [("AccountService", ["สมัคร / login", "username ห้ามซ้ำ"]), ("CatalogService", ["ค้นหาเกม", "อ่านรูปปก"]),
            ("CartService", ["เพิ่ม/ลบตะกร้า", "ห้ามซื้อเกมที่มีแล้ว"]), ("PurchaseService", ["ชำระเงินใน", "transaction เดียว"]),
            ("LibraryService", ["Game List", "จำลองการเล่น"]), ("RefundService", ["คืนเงินตามเงื่อนไข", "เอาเกมออกจากคลัง"]),
            ("DeveloperGameService", ["สร้าง/แก้ไขเกม", "บันทึกรูปปก (bytea)"])]

    b.append(f'<rect x="40" y="226" width="1480" height="140" rx="6" fill="#eef5fc" stroke="#c5dbf1"/>')
    b.append(text(1510, 244, "REST API (Controllers) - รับ HTTP request / ตอบ status code", 12.5, "bold", "#2b5c8a", "end"))
    b.append(f'<rect x="40" y="410" width="1480" height="290" rx="6" fill="#f3f9ee" stroke="#cfe3c0"/>')
    b.append(text(1510, 428, "Domain Layer (Business Logic)", 12.5, "bold", "#3d6b22", "end"))
    b.append(f'<rect x="40" y="724" width="1480" height="140" rx="6" fill="#fdf3ea" stroke="#efd3b8"/>')
    b.append(text(52, 742, "Data Access Layer (GameStore.DataAccess)", 12.5, "bold", "#8a4b12", "start"))

    for i, (n, d) in enumerate(ctrls):
        b.append(comp(xs[i], 252, cw, 104, n, "Controller", d, new=(i == 6)))
    for i, (n, d) in enumerate(svcs):
        b.append(comp(xs[i], 436, cw, 104, n, "C# class", d, new=(i == 6)))
        b.append(arrow([(xs[i] + cw / 2, 356), (xs[i] + cw / 2, 432)], "ส่งงานต่อให้", xs[i] + cw / 2 + 6, 398, anchor="start"))

    b.append(arrow([(780, 170), (780, 222)], "เรียก REST API [JSON/HTTP, multipart สำหรับรูป]", 790, 190, anchor="start"))

    b.append(comp(50, 590, cw, 96, "PasswordHasher", "static class", ["PBKDF2 + salt"]))
    b.append(arrow([(145, 540), (145, 586)], "hash/ตรวจรหัสด้วย", 152, 568, anchor="start"))
    b.append(comp(880, 590, 210, 96, "RefundPolicy", "static class", ["≤ 14 วัน และ", "เล่น < 2 ชั่วโมง"]))
    b.append(arrow([(985, 540), (985, 586)], "ใช้กฎ", 992, 568, anchor="start"))
    b.append(arrow([(1130, 540), (1094, 586)], "ใช้กฎ", 1118, 578, anchor="start"))
    b.append(comp(300, 590, 300, 96, "DomainExceptionHandler", "IExceptionHandler", ["แปลง DomainException", "-> HTTP 400/401/402/403/404/409"]))
    b.append(comp(1310, 590, cw, 96, "ImageRules", "static class", ["PNG/JPEG ≤ 2 MB", "ตรวจ magic bytes"], new=True))
    b.append(arrow([(1405, 540), (1405, 586)], "ตรวจรูปด้วย", 1412, 568, anchor="start"))

    b.append(comp(380, 752, 300, 104, "GameStoreContext", "EF Core DbContext", ["Data Mapper (ORM)", "LINQ -> SQL, Models (scaffold)"]))
    b.append(comp(900, 752, 300, 104, "SimulatedBankGateway", "IBankGateway", ["Gateway ไปยังธนาคาร", "(ธนาคารจำลอง)"]))
    b.append(arrow([(530, 700), (530, 748)], "ทุก service อ่าน/เขียนข้อมูลผ่าน [LINQ]", 540, 728, anchor="start"))
    b.append(arrow([(775, 540), (775, 712), (960, 712), (960, 748)], "ขอตัดเงินผ่าน", 784, 650, anchor="start"))
    b.append(arrow([(1180, 540), (1180, 748)], "ขอคืนเงินผ่าน", 1188, 650, anchor="start"))
    b.append(arrow([(900, 804), (684, 804)], "ใช้", 792, 796))

    b.append(cylinder(410, 920, 240, 140, C_CONTAINER, "Database", "[Container: PostgreSQL 18]", ["รวมรูปปกใน game_images"]))
    b.append(c4_box(900, 925, 300, 110, C_EXTERNAL, "Bank System", "[External - simulated]", ["ยอดเงินเก็บใน table bank_accounts"], dashed=True))
    b.append(arrow([(530, 856), (530, 916)], "อ่าน/เขียนข้อมูลลง [SQL, Npgsql]", 540, 892, anchor="start"))
    b.append(arrow([(1050, 856), (1050, 921)], "ตัดเงิน/คืนเงินที่", 1060, 892, anchor="start"))
    return doc(W, H, "\n".join(b))


# =====================================================================
# 5) Code diagram (UML class) for Purchase & Refund
# =====================================================================
def uml_class(x, y, w, name, stereo, attrs, methods, header="#85bbf0"):
    lh = 19
    hh = 46 if stereo else 30
    ah = max(1, len(attrs)) * lh + 10
    mh = max(1, len(methods)) * lh + 10
    h = hh + ah + mh
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="#2b6cb0" stroke-width="1.5"/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="{hh}" fill="{header}" stroke="#2b6cb0" stroke-width="1.5"/>']
    if stereo:
        out.append(text(x + w / 2, y + 18, f"«{stereo}»", 12, "normal", "#0b2540"))
        out.append(text(x + w / 2, y + 37, name, 15, "bold", "#0b2540"))
    else:
        out.append(text(x + w / 2, y + 21, name, 15, "bold", "#0b2540"))
    yy = y + hh + 4
    for a in attrs:
        yy += lh
        out.append(text(x + 10, yy - 4, a, 12.5, "normal", "#222", "start"))
    yy = y + hh + ah
    out.append(f'<line x1="{x}" y1="{yy}" x2="{x + w}" y2="{yy}" stroke="#2b6cb0" stroke-width="1.2"/>')
    yy += 4
    for m in methods:
        yy += lh
        out.append(text(x + 10, yy - 4, m, 12.5, "normal", "#222", "start"))
    return "\n".join(out), h


def code_diagram():
    W, H = 1400, 900
    b = [title(30, 40, "[Code] Component: การชำระเงินและคืนเงิน (UML Class Diagram)",
               "ขยายความ PurchaseService, RefundService และ Bank Gateway")]
    s, h1 = uml_class(30, 80, 430, "PurchaseService", None,
                      ["- db : GameStoreContext", "- bank : IBankGateway"],
                      ["+ CheckoutAsync(userId, CheckoutRequest)", "      : Task<PurchaseReceiptDto>",
                       "+ GetOrdersAsync(userId) : Task<List<OrderDto>>", "+ GetOrderAsync(userId, orderId) : Task<OrderDto>"])
    b.append(s)
    s, h2 = uml_class(500, 80, 430, "RefundService", None,
                      ["- db : GameStoreContext", "- bank : IBankGateway"],
                      ["+ RequestRefundAsync(userId, RefundRequest)", "      : Task<RefundReceiptDto>",
                       "+ GetRefundsAsync(userId) : Task<List<RefundDto>>", "+ GetRefundAsync(userId, refundId) : Task<RefundDto>"])
    b.append(s)
    s, h3 = uml_class(970, 80, 400, "RefundPolicy", "static",
                      ["+ MaxDaysAfterPurchase : int = 14", "+ MaxPlaytimeMinutes : int = 120"],
                      ["+ Check(orderedAt, playtimeMinutes,", "      isRefunded, now) : RefundEligibility"])
    b.append(s)
    s, _ = uml_class(1020, 400, 300, "RefundEligibility", "record", ["+ IsEligible : bool", "+ Note : string"], [])
    b.append(s)
    s, h5 = uml_class(30, 430, 430, "IBankGateway", "interface", [],
                      ["+ ChargeAsync(accountNo, amount, description)", "      : Task<BankTransactionResult>",
                       "+ RefundAsync(accountNo, amount, description)", "      : Task<BankTransactionResult>"], header="#d6e8fa")
    b.append(s)
    s, _ = uml_class(30, 700, 430, "SimulatedBankGateway", None, ["- db : GameStoreContext  (UPDATE bank_accounts)"],
                     ["+ ChargeAsync(...) : Task<BankTransactionResult>", "+ RefundAsync(...) : Task<BankTransactionResult>"])
    b.append(s)
    s, _ = uml_class(560, 430, 360, "GameStoreContext", None,
                     ["+ Orders : DbSet<Order>", "+ OrderItems : DbSet<OrderItem>", "+ LibraryItems : DbSet<LibraryItem>",
                      "+ Refunds : DbSet<Refund>", "+ CartItems : DbSet<CartItem>", "+ BankAccounts : DbSet<BankAccount>"],
                     ["+ SaveChangesAsync() : Task<int>", "+ Database.BeginTransactionAsync()"])
    b.append(s)
    s, _ = uml_class(560, 740, 360, "BankTransactionResult", "record",
                     ["+ Success : bool", "+ Reference : string?", "+ BalanceAfter : decimal?", "+ FailureReason : string?"], [])
    b.append(s)

    b.append(arrow([(245, 80 + h1), (245, 426)], "ขอตัดเงินผ่าน", 255, 400, dashed=False, marker="open", anchor="start"))
    b.append(arrow([(600, 80 + h2), (380, 426)], "ขอคืนเงินผ่าน", 500, 360, dashed=False, marker="open", anchor="start"))
    b.append(arrow([(930, 150), (966, 150)], "ตรวจ", 948, 140, marker="open"))
    b.append(arrow([(1170, 80 + h3), (1170, 396)], "«returns»", 1180, 360, marker="open", anchor="start"))
    b.append(arrow([(245, 700), (245, 430 + h5 + 4)], "implements", 255, 690, marker="hollow", anchor="start"))
    b.append(arrow([(460, 520), (510, 520), (510, 800), (556, 800)], "«returns»", 518, 700, marker="open", anchor="start"))
    b.append(f'<rect x="980" y="560" width="390" height="214" fill="#fffbe6" stroke="#d8c46a"/>')
    notes = ["หมายเหตุ", "• ทุกคลาสใช้ GameStoreContext ผ่าน attribute db", "• Service ขึ้นกับ interface IBankGateway",
             "   ไม่ขึ้นกับธนาคารจำลองโดยตรง", "   -> เปลี่ยนเป็นธนาคารจริงได้โดยไม่แก้ Domain", "• ตัดเงิน + สร้าง order + เพิ่ม Game List",
             "   อยู่ใน DB transaction เดียวกัน", "   -> ตัดเงินแล้วไม่ได้เกม เป็นไปไม่ได้"]
    for i, n in enumerate(notes):
        b.append(text(994, 584 + i * 23, n, 13 if i else 14, "bold" if i == 0 else "normal", "#5b4a00", "start"))
    b.append(f'<line x1="1050" y1="830" x2="1110" y2="830" stroke="{C_LINE}" stroke-width="1.6" marker-end="url(#open)"/>')
    b.append(text(1120, 834, "association / uses", 12, "normal", "#444", "start"))
    b.append(f'<line x1="1050" y1="858" x2="1110" y2="858" stroke="{C_LINE}" stroke-width="1.6" stroke-dasharray="7 5" marker-end="url(#hollow)"/>')
    b.append(text(1120, 862, "realization (implements)", 12, "normal", "#444", "start"))
    b.append(f'<line x1="1050" y1="884" x2="1110" y2="884" stroke="{C_LINE}" stroke-width="1.6" stroke-dasharray="7 5" marker-end="url(#open)"/>')
    b.append(text(1120, 888, "dependency", 12, "normal", "#444", "start"))
    return doc(W, H, "\n".join(b))


# =====================================================================
# 6) ER Diagram (crow's foot)
# =====================================================================
TABLE_W = 270
ROW_H = 24
HEAD_H = 32


def table(x, y, name, cols, color="#2b6cb0", note=None):
    h = HEAD_H + len(cols) * ROW_H + 8
    out = [f'<rect x="{x}" y="{y}" width="{TABLE_W}" height="{h}" rx="6" fill="#ffffff" stroke="{color}" stroke-width="1.6"/>',
           f'<path d="M{x},{y + HEAD_H} L{x},{y + 6} Q{x},{y} {x + 6},{y} L{x + TABLE_W - 6},{y} Q{x + TABLE_W},{y} {x + TABLE_W},{y + 6} L{x + TABLE_W},{y + HEAD_H} Z" fill="{color}"/>',
           text(x + 12, y + 22, name, 15, "bold", "#ffffff", "start")]
    rows = {}
    for i, (cname, ctype, key) in enumerate(cols):
        ry = y + HEAD_H + i * ROW_H
        rows[cname] = ry + ROW_H / 2 + 4
        if i % 2 == 1:
            out.append(f'<rect x="{x + 1}" y="{ry + 4}" width="{TABLE_W - 2}" height="{ROW_H}" fill="#f4f8fc"/>')
        if key:
            bc = "#c99a00" if key == "PK" else ("#2f855a" if key == "FK" else ("#b7791f" if key == "PF" else "#805ad5"))
            label = "PK" if key == "PF" else key
            out.append(f'<rect x="{x + 8}" y="{ry + 9}" width="26" height="15" rx="3" fill="{bc}"/>')
            out.append(text(x + 21, ry + 20.5, label, 9.5, "bold", "#ffffff"))
        out.append(text(x + 40, ry + 21, cname, 13, "bold" if key in ("PK", "PF") else "normal", "#222", "start"))
        out.append(text(x + TABLE_W - 10, ry + 21, ctype, 12, "normal", "#777", "end"))
    if note:
        out.append(text(x, y + h + 18, note, 12, "normal", "#666", "start", "italic"))
    return "\n".join(out), rows, h


def end_marker(x, y, direction, kind):
    dx, dy = direction
    px, py = -dy, dx
    out = []
    if kind == "many":
        base = (x - dx * 16, y - dy * 16)
        for s in (-9, 0, 9):
            out.append(f'<line x1="{base[0]}" y1="{base[1]}" x2="{x + px * s}" y2="{y + py * s}" stroke="#444" stroke-width="1.5"/>')
        bx, by = x - dx * 20, y - dy * 20
        out.append(f'<line x1="{bx + px * 8}" y1="{by + py * 8}" x2="{bx - px * 8}" y2="{by - py * 8}" stroke="#444" stroke-width="1.5"/>')
    elif kind == "one":
        for d in (8, 14):
            bx, by = x - dx * d, y - dy * d
            out.append(f'<line x1="{bx + px * 8}" y1="{by + py * 8}" x2="{bx - px * 8}" y2="{by - py * 8}" stroke="#444" stroke-width="1.5"/>')
    elif kind == "zero_one":
        bx, by = x - dx * 8, y - dy * 8
        out.append(f'<line x1="{bx + px * 8}" y1="{by + py * 8}" x2="{bx - px * 8}" y2="{by - py * 8}" stroke="#444" stroke-width="1.5"/>')
        cx, cy = x - dx * 20, y - dy * 20
        out.append(f'<circle cx="{cx}" cy="{cy}" r="5.5" fill="#ffffff" stroke="#444" stroke-width="1.5"/>')
    return "\n".join(out)


def rel(points, start_kind, end_kind, color="#444"):
    pts = " ".join(f"{x},{y}" for x, y in points)
    out = [f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="1.5"/>']

    def unit(a, b):
        vx, vy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(vx, vy)
        return (vx / n, vy / n)

    out.append(end_marker(points[0][0], points[0][1], unit(points[1], points[0]), start_kind))
    out.append(end_marker(points[-1][0], points[-1][1], unit(points[-2], points[-1]), end_kind))
    return "\n".join(out)


def er_diagram():
    W, H = 1340, 1020
    b = [title(30, 40, "ER Diagram : gamestore (PostgreSQL)",
               "ไฟล์ต้นฉบับ database/gamestore.dbml (ใช้กับ dbdiagram.io)  ·  สัญลักษณ์ crow's foot")]
    T = {}
    s, T["genres"], _ = table(40, 90, "genres", [("id", "integer", "PK"), ("name", "varchar(50)", "UQ")])
    b.append(s)
    s, T["game_images"], _ = table(40, 230, "game_images", [("game_id", "integer", "PF"), ("content_type", "varchar(50)", ""),
                                                            ("data", "bytea", ""), ("uploaded_at", "timestamp", "")],
                                   color=C_DEV, note="รูปปกเกม (binary) ไม่เกิน 2 MB")
    b.append(s)
    s, T["game_genres"], _ = table(360, 90, "game_genres", [("game_id", "integer", "PK"), ("genre_id", "integer", "PK")],
                                   note="table กลางของ many-to-many")
    b.append(s)
    s, T["games"], hg = table(680, 90, "games", [("id", "integer", "PK"), ("title", "varchar(150)", ""),
                                                ("developer", "varchar(100)", ""), ("description", "varchar(2000)", ""),
                                                ("price", "money", ""), ("release_date", "date", ""), ("is_active", "boolean", ""),
                                                ("developer_user_id", "integer", "FK")])
    b.append(s)
    s, T["cart_items"], hc = table(1030, 90, "cart_items", [("id", "integer", "PK"), ("user_id", "integer", "FK"),
                                                           ("game_id", "integer", "FK"), ("added_at", "timestamp", "")])
    b.append(s)
    s, T["users"], hu = table(1030, 400, "users", [("id", "integer", "PK"), ("username", "varchar(50)", "UQ"),
                                                   ("password_hash", "varchar(200)", ""), ("display_name", "varchar(100)", ""),
                                                   ("email", "varchar(100)", ""), ("role", "integer", ""), ("created_at", "timestamp", "")],
                              note="role: 0=Customer, 1=Developer")
    b.append(s)
    s, T["library_items"], hl = table(680, 400, "library_items", [("id", "integer", "PK"), ("user_id", "integer", "FK"),
                                                                  ("game_id", "integer", "FK"), ("order_item_id", "integer", "FK"),
                                                                  ("acquired_at", "timestamp", ""), ("playtime_minutes", "integer", ""),
                                                                  ("last_played_at", "timestamp", "")],
                                      note="Game List ของลูกค้า")
    b.append(s)
    s, T["order_items"], ho = table(360, 400, "order_items", [("id", "integer", "PK"), ("order_id", "integer", "FK"),
                                                              ("game_id", "integer", "FK"), ("price", "money", ""),
                                                              ("is_refunded", "boolean", "")],
                                    note="price = ราคา ณ วันที่ซื้อ")
    b.append(s)
    s, T["refunds"], hr = table(40, 440, "refunds", [("id", "integer", "PK"), ("order_item_id", "integer", "FK"),
                                                     ("amount", "money", ""), ("reason", "varchar(500)", ""),
                                                     ("refunded_at", "timestamp", ""), ("payment_ref", "varchar(40)", "")])
    b.append(s)
    s, T["orders"], hor = table(360, 740, "orders", [("id", "integer", "PK"), ("user_id", "integer", "FK"),
                                                     ("ordered_at", "timestamp", ""), ("total_amount", "money", ""),
                                                     ("bank_account_no", "varchar(20)", ""), ("payment_ref", "varchar(40)", "")])
    b.append(s)
    s, T["bank_accounts"], hb = table(40, 740, "bank_accounts", [("id", "integer", "PK"), ("account_no", "varchar(20)", "UQ"),
                                                                 ("owner_name", "varchar(100)", ""), ("balance", "money", "")],
                                      color="#888888", note="ธนาคารจำลอง (ระบบภายนอก) ไม่มี FK")
    b.append(s)

    R = TABLE_W
    b.append(rel([(40 + R, T["genres"]["id"]), (360, T["game_genres"]["genre_id"])], "one", "many"))
    b.append(rel([(680, T["games"]["id"]), (360 + R, T["game_genres"]["game_id"])], "one", "many"))
    b.append(rel([(680 + R, T["games"]["id"]), (1030, T["cart_items"]["game_id"])], "one", "many"))
    b.append(rel([(1165, 400), (1165, 90 + hc)], "one", "many"))
    b.append(rel([(1030, T["users"]["id"]), (680 + R, T["library_items"]["user_id"])], "one", "many"))
    b.append(rel([(870, 90 + hg), (870, 400)], "one", "many"))
    b.append(rel([(360 + R, T["order_items"]["id"]), (680, T["library_items"]["order_item_id"])], "one", "zero_one"))
    b.append(rel([(720, 90 + hg), (720, 370), (560, 370), (560, 400)], "one", "many"))
    b.append(rel([(360, T["order_items"]["id"]), (40 + R, T["refunds"]["order_item_id"])], "one", "zero_one"))
    b.append(rel([(495, 740), (495, 400 + ho)], "one", "many"))
    b.append(rel([(1265, 400 + hu), (1265, T["orders"]["user_id"]), (360 + R, T["orders"]["user_id"])], "one", "many"))
    # users (developer) 0..1 -- * games
    b.append(rel([(1090, 400), (1090, T["games"]["developer_user_id"]), (680 + R, T["games"]["developer_user_id"])],
                 "zero_one", "many", color=C_DEV))
    # games 1 -- 0..1 game_images
    b.append(rel([(680, 330), (40 + R, 330)], "one", "zero_one", color=C_DEV))

    lx, ly = 760, 890
    b.append(f'<rect x="{lx}" y="{ly}" width="540" height="110" rx="6" fill="#fafafa" stroke="#ccc"/>')
    b.append(text(lx + 12, ly + 20, "Legend  (สีเขียว = ส่วนที่เพิ่มสำหรับนักพัฒนาเกม)", 12, "bold", "#555", "start"))
    b.append(rel([(lx + 20, ly + 45), (lx + 120, ly + 45)], "one", "many"))
    b.append(text(lx + 130, ly + 49, "one-to-many (1 : *)", 12, "normal", "#444", "start"))
    b.append(rel([(lx + 20, ly + 78), (lx + 120, ly + 78)], "one", "zero_one"))
    b.append(text(lx + 130, ly + 82, "one-to-zero-or-one (1 : 0..1)", 12, "normal", "#444", "start"))
    for i, (k, c, d) in enumerate([("PK", "#c99a00", "Primary Key"), ("FK", "#2f855a", "Foreign Key"),
                                   ("PK", "#b7791f", "PK ที่เป็น FK ด้วย"), ("UQ", "#805ad5", "Unique")]):
        yy = ly + 30 + i * 19
        b.append(f'<rect x="{lx + 360}" y="{yy}" width="26" height="15" rx="3" fill="{c}"/>')
        b.append(text(lx + 373, yy + 11.5, k, 9.5, "bold", "#fff"))
        b.append(text(lx + 394, yy + 12, d, 12, "normal", "#444", "start"))
    return doc(W, H, "\n".join(b))


DIAGRAMS = [("use-case", use_case_diagram), ("c4-1-context", context_diagram), ("c4-2-container", container_diagram),
            ("c4-3-component", component_diagram), ("c4-4-code", code_diagram), ("er-diagram", er_diagram)]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in DIAGRAMS:
        with open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8") as f:
            f.write(fn())
        print("wrote", name + ".svg")
