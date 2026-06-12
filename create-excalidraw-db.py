#!/usr/bin/env python3
"""db.json va json-server uchun alohida Excalidraw chizmasi."""

import json
import random
import string

OUTPUT = "student-crud-db-diagram.excalidraw"


def uid():
    return "".join(random.choices(string.ascii_letters + string.digits, k=10))


def rect(x, y, w, h, label, bg="#faf8f4", stroke="#1e1e1e", font=16):
    rid, tid = uid(), uid()
    return [
        {
            "id": rid,
            "type": "rectangle",
            "x": x, "y": y, "width": w, "height": h,
            "angle": 0, "strokeColor": stroke, "backgroundColor": bg,
            "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
            "roughness": 1, "opacity": 100, "groupIds": [], "frameId": None,
            "roundness": {"type": 3}, "seed": random.randint(1, 99999),
            "version": 141, "versionNonce": random.randint(1, 99999),
            "isDeleted": False, "boundElements": [{"type": "text", "id": tid}],
            "updated": 1, "link": None, "locked": False,
        },
        {
            "id": tid, "type": "text",
            "x": x + 8, "y": y + h / 2 - font / 2,
            "width": w - 16, "height": font * 1.4,
            "angle": 0, "strokeColor": stroke, "backgroundColor": "transparent",
            "fillStyle": "solid", "strokeWidth": 1, "strokeStyle": "solid",
            "roughness": 1, "opacity": 100, "groupIds": [], "frameId": None,
            "roundness": None, "seed": random.randint(1, 99999),
            "version": 141, "versionNonce": random.randint(1, 99999),
            "isDeleted": False, "boundElements": None, "updated": 1,
            "link": None, "locked": False,
            "text": label, "fontSize": font, "fontFamily": 1,
            "textAlign": "center", "verticalAlign": "middle",
            "containerId": rid, "originalText": label, "lineHeight": 1.25,
        },
    ]


def text(x, y, content, size=15):
    return {
        "id": uid(), "type": "text", "x": x, "y": y,
        "width": 500, "height": size * 1.25 * (content.count("\n") + 1),
        "angle": 0, "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
        "fillStyle": "solid", "strokeWidth": 1, "strokeStyle": "solid",
        "roughness": 1, "opacity": 100, "groupIds": [], "frameId": None,
        "roundness": None, "seed": random.randint(1, 99999),
        "version": 141, "versionNonce": random.randint(1, 99999),
        "isDeleted": False, "boundElements": None, "updated": 1,
        "link": None, "locked": False,
        "text": content, "fontSize": size, "fontFamily": 1,
        "textAlign": "left", "verticalAlign": "top",
        "containerId": None, "originalText": content, "lineHeight": 1.25,
    }


def arrow(x1, y1, x2, y2, label=None, color="#5f9ea0"):
    out = [{
        "id": uid(), "type": "arrow", "x": x1, "y": y1,
        "width": x2 - x1, "height": y2 - y1,
        "angle": 0, "strokeColor": color, "backgroundColor": "transparent",
        "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
        "roughness": 1, "opacity": 100, "groupIds": [], "frameId": None,
        "roundness": {"type": 2}, "seed": random.randint(1, 99999),
        "version": 141, "versionNonce": random.randint(1, 99999),
        "isDeleted": False, "boundElements": None, "updated": 1,
        "link": None, "locked": False,
        "points": [[0, 0], [x2 - x1, y2 - y1]],
        "lastCommittedPoint": None, "startBinding": None, "endBinding": None,
        "startArrowhead": None, "endArrowhead": "arrow",
    }]
    if label:
        out.append(text(x1 + (x2-x1)/2 - 50, y1 + (y2-y1)/2 - 30, label, 13))
    return out


def build():
    elements = []
    elements.append(text(40, 20, "db.json — qanday ishlaydi?", 26))
    elements.append(text(40, 55, "json-server ma'lumotlarni shu faylda saqlaydi", 15))

    # db.json tuzilma
    elements += rect(40, 100, 340, 280, 'db.json fayli', bg="#f5f3ef", font=18)
    elements.append(text(60, 145,
        '{\n'
        '  "students": [\n'
        '    {\n'
        '      "id": "4",\n'
        '      "name": "Nilufar Yusupova",\n'
        '      "course": "IELTS",\n'
        '      "score": 6.5,\n'
        '      "active": true,\n'
        '      "createdAt": "2026-01-07..."\n'
        '    },\n'
        '    { ... yana talabalar ... }\n'
        '  ]\n'
        '}', 13))

    # json-server
    elements += rect(440, 180, 260, 70, "json-server\nnpm run server", bg="#d4ecec", stroke="#5f9ea0")
    elements += arrow(380, 240, 440, 215, "o'qiydi / yozadi")

    # API endpoints
    elements += rect(440, 300, 260, 200, "Avtomatik API yo'llari", bg="#ffffff", stroke="#5f9ea0")
    elements.append(text(455, 335,
        "GET    /students\n"
        "GET    /students/4\n"
        "POST   /students\n"
        "PATCH  /students/4\n"
        "DELETE /students/4", 14))

    # React
    elements += rect(780, 180, 220, 70, "React (fetch)\nlocalhost:5173", bg="#e8f4f4")
    elements += arrow(700, 215, 780, 215, "HTTP so'rov")

    # CRUD ta'siri
    elements.append(text(40, 420, "Har bir amal db.json ga ta'siri", 20))

    actions = [
        ("GET — Read", "db.json O'ZGARMAYDI\nFaqat o'qiladi", "#e3f2fd"),
        ("POST — Create", "Yangi qator QO'SHILADI\nid avtomatik beriladi", "#e8f5e9"),
        ("PATCH — Update", "Mavjud qator\nO'ZGARTIRILADI", "#fff3e0"),
        ("DELETE — Delete", "Qator\nO'CHIRILADI", "#ffebee"),
    ]
    x = 40
    for title, body, color in actions:
        elements += rect(x, 460, 200, 120, title, bg=color, font=15)
        elements.append(text(x + 12, 505, body, 13))
        x += 220

    # POST misol
    elements.append(text(40, 610, "Misol: POST dan keyin", 20))
    elements += rect(40, 650, 420, 150, "OLDIN: 3 ta talaba", bg="#faf8f4")
    elements.append(text(55, 685, '[ talaba1, talaba2, talaba3 ]', 14))
    elements += arrow(470, 725, 530, 725, "POST diyora")
    elements += rect(540, 650, 420, 150, "KEYIN: 4 ta talaba", bg="#e8f5e9", stroke="#5f9ea0")
    elements.append(text(555, 685,
        '[ talaba1, talaba2, talaba3,\n'
        '  { name:"diyora", id:"6I0...", ... } ]', 14))

    data = {
        "type": "excalidraw",
        "version": 2,
        "source": "student-crud-db",
        "elements": elements,
        "appState": {"gridSize": None, "viewBackgroundColor": "#ffffff"},
        "files": {},
    }
    with open(OUTPUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Yaratildi: {OUTPUT}")


if __name__ == "__main__":
    build()
