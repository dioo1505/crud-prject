#!/usr/bin/env python3
"""Student-CRUD loyihasi uchun Excalidraw chizmasi yaratish."""

import json
import random
import string

OUTPUT = "student-crud-diagram.excalidraw"


def uid():
    return "".join(random.choices(string.ascii_letters + string.digits, k=10))


def rect(x, y, w, h, label, bg="#faf8f4", stroke="#1e1e1e", font=18):
    rid, tid = uid(), uid()
    return [
        {
            "id": rid,
            "type": "rectangle",
            "x": x,
            "y": y,
            "width": w,
            "height": h,
            "angle": 0,
            "strokeColor": stroke,
            "backgroundColor": bg,
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "groupIds": [],
            "frameId": None,
            "roundness": {"type": 3},
            "seed": random.randint(1, 99999),
            "version": 141,
            "versionNonce": random.randint(1, 99999),
            "isDeleted": False,
            "boundElements": [{"type": "text", "id": tid}],
            "updated": 1,
            "link": None,
            "locked": False,
        },
        {
            "id": tid,
            "type": "text",
            "x": x + 10,
            "y": y + h / 2 - font / 2,
            "width": w - 20,
            "height": font * 1.4,
            "angle": 0,
            "strokeColor": stroke,
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "groupIds": [],
            "frameId": None,
            "roundness": None,
            "seed": random.randint(1, 99999),
            "version": 141,
            "versionNonce": random.randint(1, 99999),
            "isDeleted": False,
            "boundElements": None,
            "updated": 1,
            "link": None,
            "locked": False,
            "text": label,
            "fontSize": font,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": rid,
            "originalText": label,
            "lineHeight": 1.25,
        },
    ]


def text(x, y, content, size=16, align="left"):
    tid = uid()
    lines = content.count("\n") + 1
    return {
        "id": tid,
        "type": "text",
        "x": x,
        "y": y,
        "width": 400,
        "height": size * 1.25 * lines,
        "angle": 0,
        "strokeColor": "#1e1e1e",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "strokeStyle": "solid",
        "roughness": 1,
        "opacity": 100,
        "groupIds": [],
        "frameId": None,
        "roundness": None,
        "seed": random.randint(1, 99999),
        "version": 141,
        "versionNonce": random.randint(1, 99999),
        "isDeleted": False,
        "boundElements": None,
        "updated": 1,
        "link": None,
        "locked": False,
        "text": content,
        "fontSize": size,
        "fontFamily": 1,
        "textAlign": align,
        "verticalAlign": "top",
        "containerId": None,
        "originalText": content,
        "lineHeight": 1.25,
    }


def arrow(x1, y1, x2, y2, label=None, color="#5f9ea0"):
    aid = uid()
    elements = [
        {
            "id": aid,
            "type": "arrow",
            "x": x1,
            "y": y1,
            "width": x2 - x1,
            "height": y2 - y1,
            "angle": 0,
            "strokeColor": color,
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "groupIds": [],
            "frameId": None,
            "roundness": {"type": 2},
            "seed": random.randint(1, 99999),
            "version": 141,
            "versionNonce": random.randint(1, 99999),
            "isDeleted": False,
            "boundElements": None,
            "updated": 1,
            "link": None,
            "locked": False,
            "points": [[0, 0], [x2 - x1, y2 - y1]],
            "lastCommittedPoint": None,
            "startBinding": None,
            "endBinding": None,
            "startArrowhead": None,
            "endArrowhead": "arrow",
        }
    ]
    if label:
        mx = x1 + (x2 - x1) / 2 - 40
        my = y1 + (y2 - y1) / 2 - 20
        elements.append(text(mx, my, label, size=14))
    return elements


def line(x1, y1, x2, y2, color="#e0ddd6"):
    lid = uid()
    return {
        "id": lid,
        "type": "line",
        "x": x1,
        "y": y1,
        "width": x2 - x1,
        "height": y2 - y1,
        "angle": 0,
        "strokeColor": color,
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 2,
        "strokeStyle": "dashed",
        "roughness": 1,
        "opacity": 100,
        "groupIds": [],
        "frameId": None,
        "roundness": {"type": 2},
        "seed": random.randint(1, 99999),
        "version": 141,
        "versionNonce": random.randint(1, 99999),
        "isDeleted": False,
        "boundElements": None,
        "updated": 1,
        "link": None,
        "locked": False,
        "points": [[0, 0], [x2 - x1, y2 - y1]],
        "lastCommittedPoint": None,
        "startBinding": None,
        "endBinding": None,
        "startArrowhead": None,
        "endArrowhead": None,
    }


def build():
    elements = []

    # Sarlavha
    elements.append(text(40, 20, "Student-CRUD — loyiha chizmasi", size=28, align="left"))
    elements.append(text(40, 58, "React (5173) + json-server (3001) + db.json", size=16))

    # Brauzer katak
    browser_x, browser_y = 40, 100
    browser_w, browser_h = 700, 420
    elements += rect(browser_x, browser_y, browser_w, browser_h, "BRAUZER — localhost:5173 (Vite + React)", bg="#f5f3ef", font=16)

    # App.jsx
    app_x, app_y = 80, 160
    app_w, app_h = 620, 200
    elements += rect(app_x, app_y, app_w, app_h, "App.jsx — asosiy miya", bg="#ffffff", stroke="#5f9ea0", font=18)

    elements.append(
        text(
            app_x + 20,
            app_y + 45,
            "useState: students | loading | error | search\n"
            "useEffect → READ (GET)\n"
            "handleCreate → CREATE (POST)\n"
            "handleToggleActive → UPDATE (PATCH)\n"
            "handleDelete → DELETE",
            size=15,
        )
    )

    # StudentForm
    elements += rect(100, 390, 180, 90, "StudentForm.jsx\nforma: ism + kurs", bg="#e8f4f4", font=14)

    # StudentList
    elements += rect(340, 390, 180, 90, "StudentList.jsx\njadval: .map()", bg="#e8f4f4", font=14)

    # constants
    elements += rect(580, 390, 100, 90, "constants.js\nAPI_URL", bg="#fff8e8", font=13)

    # O'qlar App ichida
    elements += arrow(190, 360, 190, 390, color="#1e1e1e")
    elements += arrow(430, 360, 430, 390, color="#1e1e1e")
    elements.append(text(250, 365, "props", size=13))
    elements.append(text(490, 365, "props", size=13))

    # fetch o'qi pastga
    elements += arrow(390, 520, 390, 580, "fetch\nGET POST PATCH DELETE", color="#5f9ea0")

    # json-server
    elements += rect(240, 590, 300, 80, "json-server — localhost:3001\nREST API server", bg="#d4ecec", stroke="#5f9ea0", font=16)

    # db.json
    elements += arrow(390, 670, 390, 720, "o'qiydi / yozadi", color="#5f9ea0")
    elements += rect(240, 730, 300, 80, 'db.json\n{ "students": [ ... ] }', bg="#faf8f4", stroke="#1e1e1e", font=16)

    # O'ng panel — CRUD
    elements.append(text(780, 100, "CRUD — qisqacha", size=22))
    crud = [
        ("R — Read", "GET /students\nSahifa ochilganda\nsetStudents(data)"),
        ("C — Create", "POST /students\nForma yuboriladi\n[...students, yangi]"),
        ("U — Update", "PATCH /students/:id\nFaol/Nofaol\nstudents.map(...)"),
        ("D — Delete", "DELETE /students/:id\nconfirm so'raydi\nstudents.filter(...)"),
    ]
    y = 140
    colors = ["#e3f2fd", "#e8f5e9", "#fff3e0", "#ffebee"]
    for i, (title, body) in enumerate(crud):
        elements += rect(780, y, 280, 100, title, bg=colors[i], font=16)
        elements.append(text(795, y + 38, body, size=13))
        y += 115

    # Ma'lumot oqimi
    elements.append(text(780, 600, "Ma'lumot oqimi", size=22))
    elements.append(
        text(
            780,
            640,
            "1. Sahifa ochiladi\n"
            "2. fetch → json-server\n"
            "3. json-server → db.json o'qiydi\n"
            "4. JSON javob → setStudents\n"
            "5. StudentList jadval chizadi\n\n"
            "Qo'shish: forma → POST → db.json\n"
            "yangilanadi → state yangilanadi",
            size=14,
        )
    )

    # Ajratuvchi chiziq
    elements.append(line(760, 90, 760, 820))

    data = {
        "type": "excalidraw",
        "version": 2,
        "source": "student-crud-learning",
        "elements": elements,
        "appState": {
            "gridSize": None,
            "viewBackgroundColor": "#ffffff",
        },
        "files": {},
    }

    with open(OUTPUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Yaratildi: {OUTPUT}")


if __name__ == "__main__":
    build()
