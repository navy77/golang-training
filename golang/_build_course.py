from html import escape
from hashlib import sha1
from pathlib import Path
import os
import subprocess

ROOT = Path(__file__).parent

LESSONS = [
    ("เริ่มเขียน Go", "โปรแกรมแรกของเรา", "เริ่มจาก package main แล้วเรียก fmt.Println ใน main เพื่อแสดงข้อความ", "สังเกตว่าโปรแกรมเริ่มทำงานที่ func main() และข้อความอยู่ในเครื่องหมายคำพูด"),
    ("เริ่มเขียน Go", "Package และ import", "package main บอกว่าไฟล์นี้เป็นโปรแกรมที่รันได้ ส่วน import นำโค้ดจาก package fmt มาใช้", "ชื่อ fmt หน้า Println บอกว่าฟังก์ชันนี้มาจาก package ใด"),
    ("ข้อมูลพื้นฐาน", "ตัวแปรและค่าคงที่", "ใช้ตัวแปรเก็บชื่อ คะแนน ค่าเฉลี่ย และสถานะผ่าน แล้วใช้ const เก็บเกณฑ์คะแนน", "var ระบุชนิดได้ชัดเจน ส่วน := ให้ Go อนุมานชนิดจากค่าที่กำหนด"),
    ("ข้อมูลพื้นฐาน", "ชนิดข้อมูลและการแปลงค่า", "ลองใช้ string, int, float64 และ bool พร้อมแปลงชนิดก่อนนำค่าต่างชนิดมาคำนวณ", "float64(score) ใช้ในการคำนวณ และ strconv.Itoa(score) ให้ข้อความ"),
    ("ข้อมูลพื้นฐาน", "ตัวดำเนินการ", "คำนวณ เปรียบเทียบ และเชื่อมเงื่อนไขด้วยตัวดำเนินการที่ใช้บ่อย", "การหาร int ด้วย int ได้จำนวนเต็ม วงเล็บช่วยกำหนดลำดับการคำนวณ"),
    ("ควบคุมการทำงาน", "เงื่อนไข if/else", "ตรวจคะแนนด้วยเงื่อนไข แล้วเลือกข้อความตามผลที่ได้", "เครื่องหมาย >= ทำให้คะแนน 50 ผ่านเกณฑ์พอดี"),
    ("ควบคุมการทำงาน", "เลือกกรณีด้วย switch", "ใช้ switch เมื่อต้องเลือกผลจากค่าหลายกรณี", "case เดียวใส่ได้หลายค่า และ default รับค่าที่ไม่ตรงกรณีอื่น"),
    ("ควบคุมการทำงาน", "ทำซ้ำด้วย for", "ใช้ for ทำงานหลายรอบ และสะสมผลรวมระหว่างทาง", "ดูค่าเริ่มต้น เงื่อนไขหยุด และการเพิ่มค่า i ในหัวลูป"),
    ("จัดโค้ดและข้อมูล", "ฟังก์ชัน", "แยกกติกาผ่านคะแนนเป็นฟังก์ชันที่รับ int และคืน bool", "การคืนค่าเปิดทางให้เรียกใช้กติกาเดิมกับคะแนนหลายค่า"),
    ("จัดโค้ดและข้อมูล", "Array", "เก็บคะแนนสามค่าใน array ที่กำหนดจำนวนช่องไว้", "index เริ่มที่ 0 และขนาด [3]int เป็นส่วนหนึ่งของชนิดข้อมูล"),
    ("จัดโค้ดและข้อมูล", "Slice", "เก็บรายการคะแนนที่เพิ่มจำนวนสมาชิกด้วย append ได้", "append คืน slice ใหม่ที่ต้องนำมากำหนดให้ตัวแปรเดิม"),
    ("จัดโค้ดและข้อมูล", "Map", "จับคู่ชื่อกับคะแนน และตรวจว่าพบชื่อก่อนใช้ค่า", "การอ่าน map แบบสองค่าจะได้คะแนนและ found"),
    ("จัดโค้ดและข้อมูล", "Struct", "รวมชื่อและคะแนนของนักเรียนไว้ในข้อมูลก้อนเดียว", "เข้าถึงแต่ละ field ด้วยจุด เช่น student.Score"),
    ("จัดโค้ดและข้อมูล", "Method", "ผูกการตรวจคะแนนเข้ากับ Student ผ่าน method", "receiver ทำให้เรียก student.IsPassing() ได้"),
    ("จัดโค้ดและข้อมูล", "Pointer", "ใช้ pointer receiver เมื่อต้องการแก้ข้อมูล Student ตัวเดิม", "หลัง AddPoints คะแนนของ student เปลี่ยนจริง"),
    ("จัดโค้ดและข้อมูล", "Interface", "กำหนดความสามารถที่ต้องมีด้วย method แล้วส่งค่าที่ทำตามเงื่อนไขเข้าไปใช้", "Student ใช้เป็น Describer ได้เพราะมี Describe() string"),
    ("จัดโค้ดและข้อมูล", "Error", "คืน error เมื่อคะแนนไม่อยู่ในช่วงที่รับได้ แล้วตรวจ err ก่อนใช้ผล", "ค่า nil หมายถึงไม่มีข้อผิดพลาด"),
    ("ใช้งานจริง", "Module และ package", "แยกการสรุปคะแนนไว้ใน package report แล้วเรียกจาก main", "ชื่อ Result ขึ้นต้นด้วยตัวใหญ่เพื่อให้ package อื่นเรียกใช้ได้"),
    ("ใช้งานจริง", "อ่านและเขียนไฟล์", "เขียนข้อมูลลงไฟล์ชั่วคราว อ่านกลับมา และจัดการข้อผิดพลาด", "ทุกการทำงานกับไฟล์อาจผิดพลาด จึงต้องตรวจ err"),
    ("ใช้งานจริง", "แบบฝึกสรุปคะแนน", "รวม slice, struct, method และ map เพื่อสรุปจำนวนคนผ่าน", "เพิ่มนักเรียนหนึ่งคนแล้วตรวจว่ายอดเปลี่ยนตามข้อมูล"),
    ("ทำงานพร้อมกัน", "Goroutine", "เริ่มเตรียมอาหารหลายรายการพร้อมกัน แล้วรอให้ครบด้วย WaitGroup", "main ต้องรอให้งานเสร็จ ลำดับที่พิมพ์อาจเปลี่ยนได้"),
    ("ทำงานพร้อมกัน", "Channel", "ให้แต่ละงานส่งชื่ออาหารที่ทำเสร็จกลับมาทาง channel", "ตัวอย่างรู้จำนวนงาน จึงรับค่าจาก channel ตามจำนวนนั้น"),
    ("ทำงานพร้อมกัน", "WaitGroup กับ channel", "รอทุกงาน ปิด channel แล้วรับผลจนหมดด้วย range", "จำนวนอาหารเปลี่ยนได้ โดยไม่ต้องแก้จำนวนรอบที่รับผล"),
]


def excerpt(source: str, number: int) -> str:
    lines = source.splitlines()
    if number == 5:
        return "\n".join(lines[:-2])
    if number >= 13 and number != 19:
        return "\n".join(lines[:24])
    start = next((i for i, line in enumerate(lines) if line.startswith("func main()")), 0)
    end = next((i for i in range(start + 1, len(lines)) if lines[i] == "}"), len(lines) - 1)
    return "\n".join(lines[start : min(end + 1, start + 18)])


data_type_table = '''<div class="type-reference"><h3>ชนิดข้อมูลพื้นฐานของ Go</h3>
<p>เริ่มฝึกจาก <code>string</code>, <code>int</code>, <code>float64</code> และ <code>bool</code> ก่อน ตารางนี้ใช้ดูชื่อชนิดอื่นเมื่อพบในโค้ด</p>
<div class="table-scroll"><table><thead><tr><th>กลุ่ม</th><th>ชนิดข้อมูล</th><th>ใช้เก็บ</th></tr></thead><tbody>
<tr><td>ตรรกะ</td><td><code>bool</code></td><td><code>true</code> หรือ <code>false</code></td></tr>
<tr><td>ข้อความ</td><td><code>string</code></td><td>ข้อความ เช่น ชื่อ</td></tr>
<tr><td>จำนวนเต็มมีเครื่องหมาย</td><td><code>int</code>, <code>int8</code>, <code>int16</code>, <code>int32</code>, <code>int64</code></td><td>จำนวนเต็มบวกและลบ</td></tr>
<tr><td>จำนวนเต็มไม่มีเครื่องหมาย</td><td><code>uint</code>, <code>uint8</code>, <code>uint16</code>, <code>uint32</code>, <code>uint64</code>, <code>uintptr</code></td><td>จำนวนเต็มตั้งแต่ศูนย์ขึ้นไป โดย <code>uintptr</code> ใช้กับค่าขนาดพอเก็บ pointer</td></tr>
<tr><td>ชื่อเรียกแทน</td><td><code>byte</code> = <code>uint8</code>, <code>rune</code> = <code>int32</code></td><td>ไบต์และ Unicode code point</td></tr>
<tr><td>ทศนิยม</td><td><code>float32</code>, <code>float64</code></td><td>จำนวนที่มีส่วนทศนิยม</td></tr>
<tr><td>จำนวนเชิงซ้อน</td><td><code>complex64</code>, <code>complex128</code></td><td>จำนวนที่มีส่วนจริงและส่วนจินตภาพ</td></tr>
</tbody></table></div>
<h3>ชนิดข้อมูลที่เรียนต่อ</h3><p>Go ยังมีชนิดที่ใช้รวมข้อมูลหรือกำหนดพฤติกรรม ได้แก่ <a href="#10_array">array</a>, <a href="#11_slice">slice</a>, <a href="#12_map">map</a>, <a href="#13_struct">struct</a>, <a href="#15_pointer">pointer</a>, <a href="#16_interface">interface</a>, <a href="#09_function">function</a> และ <a href="#22_channel">channel</a></p></div>'''


def box(x: int, y: int, width: int, label: str, detail: str = "") -> str:
    center = x + width / 2
    text = f'<text x="{center}" y="{y + 37}" class="diagram-main">{escape(label)}</text>'
    if detail:
        text += f'<text x="{center}" y="{y + 61}" class="diagram-detail">{escape(detail)}</text>'
    return f'<rect x="{x}" y="{y}" width="{width}" height="82" rx="10" class="diagram-box"/>{text}'


def arrow(x1: int, y1: int, x2: int, y2: int, label: str = "") -> str:
    line = f'<path d="M{x1} {y1} L{x2} {y2}" class="diagram-arrow" marker-end="url(#arrowhead)"/>'
    if label:
        line += f'<text x="{(x1 + x2) / 2}" y="{min(y1, y2) - 9}" class="diagram-detail">{escape(label)}</text>'
    return line


def diagram(title: str, caption: str, content: str) -> str:
    marker_id = "arrowhead-" + sha1(title.encode("utf-8")).hexdigest()[:8]
    content = content.replace("url(#arrowhead)", f"url(#{marker_id})")
    return f'''<figure class="concept-diagram"><div class="diagram-scroll"><svg viewBox="0 0 760 220" role="img" aria-label="{escape(title)}. {escape(caption)}" xmlns="http://www.w3.org/2000/svg">
    <defs><marker id="{marker_id}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#087da4"/></marker></defs>
    {content}</svg></div><figcaption><strong>{escape(title)}</strong> {escape(caption)}</figcaption></figure>'''


def lesson_diagram(number: int) -> str:
    if number == 10:
        cells = "".join(box(80 + i * 155, 55, 130, str(value), f"index {i}") for i, value in enumerate((49, 50, 51)))
        return diagram("Array มีขนาดคงที่", "[3]int มี 3 ช่อง และ scores[0] คือ 49", cells + '<text x="380" y="182" class="diagram-detail">len(scores) = 3</text>')
    if number == 11:
        before = box(35, 35, 295, "49   50   51", "[]int เริ่มต้น 3 ค่า")
        after = box(430, 35, 295, "49   50   51   40", "หลัง append มี 4 ค่า")
        return diagram("Slice เพิ่มสมาชิกได้", "append(scores, 40) ทำให้รายการมี 4 ค่า", before + arrow(340, 76, 420, 76, "append 40") + after)
    if number == 12:
        rows = box(35, 12, 210, "มะลิ", "75") + box(275, 12, 210, "ต้น", "49 → 50") + box(515, 12, 210, "ฟ้า", "เพิ่มใหม่ 81")
        return diagram("Map จับคู่ชื่อกับคะแนน", "ค้นชื่อฟ้าแล้วได้คะแนน 81 และ found เป็น true", rows + '<text x="380" y="165" class="diagram-detail">scores["ฟ้า"] → 81, true · len(scores) = 3</text>')
    if number == 15:
        content = box(30, 45, 225, "student", "มะลิ · 45 คะแนน") + arrow(265, 86, 480, 86, "AddPoints(5)") + box(490, 45, 225, "student ตัวเดิม", "มะลิ · 50 คะแนน")
        return diagram("Pointer แก้ข้อมูลตัวเดิม", "method ที่รับ *Student เพิ่มคะแนนของ student จาก 45 เป็น 50", content)
    if number == 16:
        content = box(25, 45, 205, "Student", "Describe() string") + arrow(240, 86, 490, 86, "ตรงตาม method") + box(500, 45, 225, "Describer", "printDescription รับได้")
        return diagram("Interface ดูจาก method", "Student ใช้เป็น Describer ได้เพราะมี Describe() string", content)
    if number == 18:
        content = box(25, 45, 205, "package main", "main.go") + arrow(240, 86, 490, 86, "report.Result") + box(500, 45, 225, "package report", "มะลิ ได้ 75 คะแนน: ผ่าน")
        return diagram("เรียกข้าม package", "main เรียก Result จาก report แล้วรับข้อความสรุปกลับมา", content)
    if number == 21:
        dishes = box(20, 25, 215, "ข้าวผัด", "30 ms") + box(270, 25, 215, "ไข่ดาว", "10 ms") + box(520, 25, 215, "ต้มจืด", "20 ms")
        return diagram("Goroutine ทำงานพร้อมกัน", "WaitGroup รอทั้งสามงานก่อน main แสดงข้อความสรุป ลำดับเสร็จอาจเปลี่ยนได้", dishes + '<text x="380" y="170" class="diagram-detail">jobs.Add(3) → เริ่ม 3 งาน → jobs.Wait() → สรุป</text>')
    if number == 22:
        content = box(20, 45, 210, "3 goroutines", "ส่งชื่ออาหาร") + arrow(240, 86, 310, 86) + box(320, 45, 130, "channel", "string") + arrow(460, 86, 530, 86) + box(540, 45, 195, "main", "รับ 3 ครั้ง")
        return diagram("Channel ส่งผลกลับ", "งานแต่ละรายการส่งชื่อผ่าน channel และ main รับครบ 3 ค่า", content)
    if number == 23:
        content = box(15, 45, 190, "งานทุกชิ้น", "ส่งชื่อ") + arrow(215, 86, 285, 86) + box(295, 45, 165, "channel", "ส่งผล") + arrow(470, 86, 540, 86) + box(550, 45, 195, "main", "range รับจนปิด")
        return diagram("รอ ส่งผล แล้วปิด channel", "WaitGroup รอให้ทุกงานส่งเสร็จ จากนั้นปิด channel เพื่อให้ range จบ", content + '<text x="380" y="174" class="diagram-detail">jobs.Wait() → close(finished) → สรุปจำนวนที่รับ</text>')
    return ""


def lesson_html(number: int, folder: Path, info: tuple[str, str, str, str]) -> str:
    group, title, description, note = info
    source = (folder / "main.go").read_text(encoding="utf-8")
    exercise = next((line.removeprefix("// แบบฝึก:").strip() for line in source.splitlines() if line.startswith("// แบบฝึก:")), "ลองเปลี่ยนข้อมูลแล้วรันอีกครั้ง")
    code = escape(source)
    snippet = escape(excerpt(source, number))
    folder_name = folder.name
    extra_file = ''
    if number == 18:
        extra_file = '<p class="extra-file">บทนี้มีอีกไฟล์สำหรับ package report <a href="18_module_package/report/report.go">เปิด report.go</a></p>'
    if number <= 20:
        environment = os.environ.copy()
        environment["GOCACHE"] = str(ROOT.parent / ".go-build-cache")
        result = subprocess.run(["go", "run", "."], cwd=folder, env=environment, capture_output=True, text=True, encoding="utf-8", check=True)
        output_html = f'<div class="output"><h3>ผลลัพธ์ตัวอย่าง</h3><pre>{escape(result.stdout)}</pre></div>'
    else:
        output_html = '<p class="order-note">ลำดับอาหารที่เสร็จอาจต่างกันในแต่ละครั้ง แต่ต้องแสดงครบทุกงาน</p>'
    return f'''<section class="lesson" id="{folder_name}" aria-labelledby="title-{number}">
      <div class="lesson-heading"><span class="lesson-number">{number:02d}</span><div><p class="group">{escape(group)}</p><h2 id="title-{number}">{escape(title)}</h2></div></div>
      <p class="lesson-intro">{escape(description)}</p>
      <p class="observation"><strong>ลองสังเกต</strong> {escape(note)}</p>
      {data_type_table if number == 4 else ''}
      {lesson_diagram(number)}
      <div class="code-heading"><h3>ดูส่วนสำคัญของโค้ด</h3><span>main.go</span></div>
      <pre class="snippet"><code>{snippet}</code></pre>
      <template id="code-{number}">{code}</template>
      <div class="code-actions"><button class="copy-button" type="button" data-code="code-{number}">คัดลอกโค้ดเต็ม</button><a href="{folder_name}/main.go">เปิด main.go</a></div>
      {extra_file}
      {output_html}
      <div class="practice"><div><h3>ลองทำเอง</h3><p>{escape(exercise)}</p></div><div><h3>วิธีรัน</h3><code>cd {folder_name}</code><code>go run .</code></div></div>
    </section>'''


folders = sorted(p for p in ROOT.iterdir() if p.is_dir() and (p / "main.go").exists())
assert len(folders) == len(LESSONS) == 23
toc = "\n".join(f'<a href="#{folder.name}"><span>{i:02d}</span>{escape(info[1])}</a>' for i, (folder, info) in enumerate(zip(folders, LESSONS), 1))
sections = "\n".join(lesson_html(i, folder, info) for i, (folder, info) in enumerate(zip(folders, LESSONS), 1))

html = '''<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<title>เรียน Go ทีละบท</title>
<style>
:root{--paper:#f7f9fa;--white:#fff;--ink:#172b39;--muted:#55707e;--line:#d9e3e7;--blue:#087da4;--pale:#e8f5f8;--code:#142b38;--code-text:#e6f2f5}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--paper);color:var(--ink);font-family:"Noto Sans Thai","Tahoma",sans-serif;line-height:1.7}button,a{font:inherit}a{color:var(--blue)}:focus-visible{outline:3px solid #f0ad36;outline-offset:3px}
.layout{display:grid;grid-template-columns:270px minmax(0,1fr);max-width:1480px;margin:auto}.sidebar{position:sticky;top:0;align-self:start;height:100vh;overflow:auto;padding:28px 20px;border-right:1px solid var(--line);background:var(--white)}.brand{display:flex;align-items:center;gap:10px;font-size:1.2rem;font-weight:750;color:var(--ink);text-decoration:none;margin-bottom:26px}.brand-mark{display:grid;place-items:center;width:36px;height:36px;border-radius:9px;background:var(--blue);color:white;font-family:monospace;font-weight:700}.toc{display:grid;gap:2px}.toc a{display:flex;gap:12px;align-items:center;padding:7px 10px;border-radius:7px;color:var(--ink);text-decoration:none;font-size:.9rem}.toc a span{color:var(--muted);font-family:Consolas,monospace;font-size:.8rem}.toc a:hover,.toc a[aria-current="location"]{background:var(--pale);color:#075b78}.toc a[aria-current="location"]{font-weight:700}
main{min-width:0;padding:0 clamp(24px,5vw,82px) 100px}.hero{max-width:850px;padding:78px 0 66px;border-bottom:1px solid var(--line)}.hero h1{font-size:clamp(2.6rem,6vw,5.6rem);letter-spacing:-.045em;line-height:1.14;margin:0 0 18px}.hero p{max-width:620px;color:var(--muted);font-size:1.15rem;margin:0}.hero .start{display:inline-block;margin-top:27px;padding:10px 18px;background:var(--blue);color:#fff;border-radius:7px;text-decoration:none;font-weight:700}.hero .count{color:var(--blue);font-family:Consolas,monospace;font-size:1rem;font-weight:700;margin-bottom:14px}.lesson{max-width:850px;padding:74px 0 80px;border-bottom:1px solid var(--line);scroll-margin-top:20px}.lesson-heading{display:flex;gap:20px;align-items:flex-start}.lesson-number{font:700 1.5rem Consolas,monospace;color:var(--blue);padding-top:4px}.group{margin:0;color:var(--muted);font-size:.9rem}.lesson h2{font-size:clamp(1.8rem,3vw,2.5rem);line-height:1.3;margin:0}.lesson-intro{font-size:1.08rem;max-width:680px;margin:25px 0 16px}.observation{max-width:680px;padding:14px 18px;background:var(--pale);border-left:3px solid var(--blue);border-radius:0 7px 7px 0;margin:0 0 30px}.observation strong{margin-right:8px}.code-heading,.code-actions{display:flex;align-items:center;justify-content:space-between;gap:16px}.code-heading h3,.practice h3{font-size:1rem;margin:0 0 10px}.code-heading span{color:var(--muted);font: .85rem Consolas,monospace}.snippet{margin:0;background:var(--code);color:var(--code-text);padding:24px;border-radius:9px;overflow:auto;font: .91rem/1.65 Consolas,"Courier New",monospace;tab-size:4}.snippet code{font:inherit;white-space:pre}.code-actions{justify-content:flex-start;margin:15px 0 28px}.copy-button{border:0;border-radius:7px;background:var(--blue);color:white;padding:9px 15px;cursor:pointer;font-weight:700}.copy-button:hover{background:#086783}.practice{display:grid;grid-template-columns:1fr 1fr;gap:20px}.practice>div{background:var(--white);border:1px solid var(--line);border-radius:8px;padding:18px}.practice p{margin:0}.practice code{display:block;font: .9rem/1.6 Consolas,monospace;color:var(--ink)}.mobile-top{display:none}.status{position:fixed;bottom:20px;right:20px;background:var(--ink);color:#fff;padding:10px 16px;border-radius:7px;opacity:0;pointer-events:none;transition:opacity .15s}.status.show{opacity:1}
.output{margin:0 0 28px}.output h3{font-size:1rem;margin:0 0 10px}.output pre{margin:0;padding:15px 18px;border:1px solid var(--line);border-radius:7px;background:var(--white);overflow:auto;font:.9rem/1.6 Consolas,monospace}.order-note{margin:0 0 28px;color:var(--muted)}
.type-reference{margin:28px 0 34px}.type-reference h3{font-size:1.05rem;margin:24px 0 8px}.type-reference p{margin:0 0 12px;max-width:680px}.type-reference code{font-family:Consolas,monospace}.table-scroll{overflow-x:auto}.type-reference table{width:100%;border-collapse:collapse;background:var(--white);font-size:.9rem}.type-reference th,.type-reference td{text-align:left;vertical-align:top;border-bottom:1px solid var(--line);padding:10px 12px}.type-reference th{background:var(--pale);font-weight:700}
.concept-diagram{margin:0 0 34px;border:1px solid var(--line);border-radius:9px;background:var(--white);overflow:hidden}.diagram-scroll{overflow-x:auto}.concept-diagram svg{display:block;width:100%;min-width:600px;height:auto;max-height:220px}.diagram-box{fill:var(--pale);stroke:#82bfce;stroke-width:1.5}.diagram-arrow{fill:none;stroke:var(--blue);stroke-width:2.5}.diagram-main,.diagram-detail{text-anchor:middle;fill:var(--ink);font-family:"Noto Sans Thai","Tahoma",sans-serif}.diagram-main{font-size:18px;font-weight:700}.diagram-detail{font-size:14px;fill:var(--muted)}.concept-diagram figcaption{padding:10px 16px;border-top:1px solid var(--line);font-size:.9rem}.concept-diagram figcaption strong{margin-right:8px}
@media(max-width:800px){.layout{display:block}.mobile-top{display:flex;position:sticky;top:0;z-index:5;align-items:center;justify-content:space-between;background:var(--white);border-bottom:1px solid var(--line);padding:10px 18px}.mobile-top strong{font-size:1rem}.menu-button{background:var(--white);border:1px solid var(--line);border-radius:7px;padding:6px 12px;color:var(--ink)}.sidebar{display:none;position:fixed;z-index:6;top:53px;left:0;right:0;width:auto;height:min(75vh,650px);box-shadow:0 20px 45px #172b3926}.sidebar.open{display:block}.sidebar .brand{display:none}main{padding:0 20px 70px}.hero{padding:55px 0}.lesson{padding:56px 0;scroll-margin-top:64px}.practice{grid-template-columns:1fr}.snippet{padding:18px}.status{left:16px;right:16px;text-align:center}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.status{transition:none}}
</style>
</head>
<body>
<div class="mobile-top"><strong>เรียน Go ทีละบท</strong><button class="menu-button" type="button" aria-controls="course-nav" aria-expanded="false">เลือกบท</button></div>
<div class="layout"><aside class="sidebar" id="course-nav"><a class="brand" href="#top"><span class="brand-mark">Go</span>เรียน Go ทีละบท</a><nav class="toc" aria-label="สารบัญบทเรียน">
<!--TOC-->
</nav></aside><main id="top"><header class="hero"><p class="count">23 บทเรียน</p><h1>เริ่มเขียน Go<br>ทีละบท</h1><p>อ่านตัวอย่างสั้น ๆ ลองแก้โค้ด แล้วรันด้วยตัวเอง เลือกบทจากสารบัญเพื่อกลับมาทบทวนได้ทุกเมื่อ</p><a class="start" href="#01_hello">เริ่มบทแรก</a></header>
<!--SECTIONS-->
</main></div><div class="status" role="status" aria-live="polite"></div>
<script>
const menuButton=document.querySelector('.menu-button');
const sidebar=document.querySelector('.sidebar');
menuButton.addEventListener('click',()=>{const open=sidebar.classList.toggle('open');menuButton.setAttribute('aria-expanded',String(open));});
document.querySelectorAll('.toc a').forEach(link=>link.addEventListener('click',()=>{sidebar.classList.remove('open');menuButton.setAttribute('aria-expanded','false');}));
const status=document.querySelector('.status');let statusTimer;
function announce(message){status.textContent=message;status.classList.add('show');clearTimeout(statusTimer);statusTimer=setTimeout(()=>status.classList.remove('show'),3000);}
async function copyText(value){if(navigator.clipboard&&window.isSecureContext){await navigator.clipboard.writeText(value);return;}const field=document.createElement('textarea');field.value=value;field.style.position='fixed';field.style.opacity='0';document.body.append(field);field.select();const copied=document.execCommand('copy');field.remove();if(!copied)throw new Error('copy failed');}
document.querySelectorAll('.copy-button').forEach(button=>button.addEventListener('click',async()=>{const source=document.getElementById(button.dataset.code).content.textContent;try{await copyText(source);announce('คัดลอกโค้ดเต็มแล้ว');}catch{announce('คัดลอกไม่ได้ กรุณาเปิด main.go แล้วคัดลอกโค้ด');}}));
const links=[...document.querySelectorAll('.toc a')];const sections=[...document.querySelectorAll('.lesson')];
if('IntersectionObserver'in window){const observer=new IntersectionObserver(entries=>{const visible=entries.filter(item=>item.isIntersecting).sort((a,b)=>b.intersectionRatio-a.intersectionRatio)[0];if(!visible)return;links.forEach(link=>{if(link.hash==='#'+visible.target.id)link.setAttribute('aria-current','location');else link.removeAttribute('aria-current');});},{rootMargin:'-15% 0px -65% 0px'});sections.forEach(section=>observer.observe(section));}
</script>
</body></html>'''

(ROOT / "index.html").write_text(html.replace("<!--TOC-->", toc).replace("<!--SECTIONS-->", sections), encoding="utf-8")
