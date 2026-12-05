# อาหารไทย 4 ภาค · Thai Regional Dishes

ชุดข้อมูลเปิด (open data) รวบรวมอาหารไทยแยกตามภาค ได้แก่ ภาคเหนือ ภาคอีสาน ภาคกลาง และภาคใต้ พร้อมชื่อไทย ชื่ออังกฤษ ประเภท วัตถุดิบหลัก และคำอธิบายสั้น ๆ

An open dataset of Thai dishes grouped by region (North, Isan, Central, South), with Thai and English names, category, main ingredients and a short Thai description.

## ไฟล์ข้อมูล

| ไฟล์ | รายละเอียด |
|---|---|
| `data/dishes.json` | ข้อมูลหลัก แก้ไขที่ไฟล์นี้ |
| `data/dishes.csv` | สร้างอัตโนมัติจาก JSON เปิดใน Excel หรือ Google Sheets ได้ |

## โครงสร้างข้อมูล

| ช่อง | ความหมาย | ตัวอย่าง |
|---|---|---|
| `id` | รหัสไม่ซ้ำ `<ภาค>-<เลข>` | `north-001` |
| `name_th` | ชื่อภาษาไทย | ข้าวซอย |
| `name_en` | ชื่อภาษาอังกฤษหรือคำทับศัพท์ | Khao Soi |
| `region` | `north` / `isan` / `central` / `south` | `north` |
| `province` | จังหวัดที่เป็นต้นตำรับ (ใส่เมื่อชัดเจน) | ภูเก็ต |
| `category` | ประเภท เช่น `curry`, `soup`, `noodle`, `chili_dip`, `salad`, `larb` | `noodle` |
| `main_ingredients` | วัตถุดิบหลัก | ["บะหมี่ไข่", "กะทิ"] |
| `description_th` | คำอธิบายสั้น ๆ | … |

## ร่วมพัฒนา

ยินดีรับการเพิ่มเมนู แก้ข้อมูลผิด และเพิ่มภาคตะวันออกหรือภาคตะวันตก ดูวิธีได้ที่ [CONTRIBUTING.md](CONTRIBUTING.md)

ก่อนส่ง Pull Request ให้รัน

```
python scripts/build.py
```

## สัญญาอนุญาต

- ข้อมูลในโฟลเดอร์ `data/`: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) ใช้ได้ทุกวัตถุประสงค์ รวมถึงเชิงพาณิชย์ เพียงให้เครดิตโปรเจกต์นี้
- โค้ดในโฟลเดอร์ `scripts/`: MIT
