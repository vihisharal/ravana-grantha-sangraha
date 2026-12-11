import os
import re
import glob
import markdown
from weasyprint import HTML, CSS

GRANTHAS = [
    {
        "folder": "01-arkaprakasha",
        "title": "१. अर्कप्रकाश (Arka Prakasha)",
        "category": "आयुर्वेद व अर्क विज्ञान",
        "desc": "वनस्पती, फळे, मसाले व खनिजांचे वाफेद्वारे अर्क (Distillation) काढण्याचे १,००० श्लोकांचे व १० शतकांचे परिपूर्ण शास्त्र.",
        "subfolders": [f"shatak-{i:02d}" for i in range(1, 11)],
        "sub_label": "शतक"
    },
    {
        "folder": "02-kumaratantra",
        "title": "२. कुमारतंत्र (Kumara Tantra)",
        "category": "बालरोग व स्त्रीरोग चिकित्सा",
        "desc": "लहान मुलांचे आजार, बालग्रह, संसर्गजन्य रोग आणि गर्भवती स्त्रियांच्या आरोग्याचे प्राचीन चिकित्सा शास्त्र.",
        "subfolders": [],
        "sub_label": "अध्याय"
    },
    {
        "folder": "03-nadi-pariksha",
        "title": "३. नाडीपरीक्षा (Nadi Pariksha)",
        "category": "आयुर्वेदिक निदानशास्त्र",
        "desc": "हाताच्या नाडीच्या गतीवरून वात, पित्त आणि कफ या त्रिदोषांचे व शरीरातील आजारांचे अचूक निदान करण्याचे शास्त्र.",
        "subfolders": [],
        "sub_label": "प्रकरण"
    },
    {
        "folder": "04-ravana-samhita",
        "title": "४. रावण संहिता (Ravana Samhita)",
        "category": "ज्योतिष, वास्तुशास्त्र व औषधी संग्रह",
        "desc": "ग्रह-नक्षत्रांचा अभ्यास, जन्मकुंडली, वास्तुशास्त्र आणि व्यावहारिक वनौषधी प्रयोगांचा विशाल संग्रह ग्रंथ.",
        "subfolders": [],
        "sub_label": "अध्याय"
    },
    {
        "folder": "05-aruna-samhita",
        "title": "५. अरुण संहिता (Aruna Samhita)",
        "category": "सामुद्रिक शास्त्र व फलज्योतिष",
        "desc": "सूर्याचा सारथी अरुण आणि रावण यांच्या संवादातून उलगडणारे जन्मकुंडली, हस्तरेषा व सामुद्रिक शास्त्र.",
        "subfolders": [],
        "sub_label": "अध्याय"
    },
    {
        "folder": "06-shiva-tandava-stotra",
        "title": "६. शिवतांडव स्तोत्र (Shiva Tandava Stotram)",
        "category": "संस्कृत काव्य व छंदशास्त्र",
        "desc": "पंचचामर छंदातील ओजस्वी संस्कृत स्तोत्र, मूळ पाठ, तीन-टप्प्यांचा शब्दकोश व काव्यशास्त्रीय निरूपण.",
        "subfolders": [],
        "sub_label": "श्लोक खंड"
    },
    {
        "folder": "07-uddisha-tantra",
        "title": "७. उड्डीशतंत्र (Uddisha Tantra)",
        "category": "वनौषधी प्रयोग व तंत्रशास्त्र",
        "desc": "दहा पटलांमध्ये विभागलेला वनौषधींचे विशेष गुणधर्म आणि पारंपरिक प्रयोगांचा ऐतिहासिक संग्रह.",
        "subfolders": [f"patal-{i:02d}" for i in range(1, 11)],
        "sub_label": "पटल"
    },
    {
        "folder": "08-dashapatalatmaka-tantra",
        "title": "८. दशपटलात्मक तंत्र (Dashapatalatmaka Tantra)",
        "category": "उपासना व पारंपरिक पद्धती",
        "desc": "दहा पटलांतील पारंपरिक उपासना पद्धती आणि सांस्कृतिक संदर्भांचे शास्त्रीय संकलन.",
        "subfolders": [f"patal-{i:02d}" for i in range(1, 11)],
        "sub_label": "पटल"
    },
    {
        "folder": "09-indrajala",
        "title": "९. इंद्रजाल (Indrajala)",
        "category": "प्राचीन वनस्पती व लोकविद्या संदर्भ",
        "desc": "अथर्ववेदमूलक प्राचीन विद्या, वनस्पतींचे अद्भुत गुणधर्म आणि ऐतिहासिक संदर्भांचा चिकित्सक अभ्यास.",
        "subfolders": [],
        "sub_label": "विभाग"
    },
    {
        "folder": "10-anka-prakasha",
        "title": "१०. अंकप्रकाश (Anka Prakasha)",
        "category": "प्राचीन अंकशास्त्र व संख्याशास्त्र",
        "desc": "प्राचीन भारतीय संख्याशास्त्र आणि अंकगणिताशी संबंधित उपलब्ध ऐतिहासिक संदर्भ.",
        "subfolders": [],
        "sub_label": "विभाग"
    },
    {
        "folder": "11-prakrit-kamadhenu",
        "title": "११. प्राकृत कामधेनु (Prakrit Kamadhenu)",
        "category": "प्राकृत भाषा व व्याकरण",
        "desc": "प्राकृत भाषेचे व्याकरण, शब्दांची व्युत्पत्ती आणि प्राचीन भाषाशास्त्रावरील उपलब्ध संदर्भ.",
        "subfolders": [],
        "sub_label": "विभाग"
    },
    {
        "folder": "12-prakrit-lankeshwar",
        "title": "१२. प्राकृत लंकेश्वर (Prakrit Lankeshwar)",
        "category": "प्राकृत साहित्य व छंदशास्त्र",
        "desc": "प्राकृत भाषेतील काव्यरचना आणि साहित्यशास्त्राच्या नियमांचे ऐतिहासिक संकलन.",
        "subfolders": [],
        "sub_label": "विभाग"
    },
    {
        "folder": "13-ravaniyam-rigveda-bhashya",
        "title": "१३. रावणीयम् / ऋग्वेद भाष्य (Ravaniyam)",
        "category": "वेदभाष्य व स्वरशास्त्र",
        "desc": "ऋग्वेद संहितेवरील भाष्य आणि वैदिक उच्चारण-स्वरशास्त्रातील उपलब्ध ऐतिहासिक उल्लेख.",
        "subfolders": [],
        "sub_label": "विभाग"
    }
]

MARATHI_DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")

def to_marathi_num(num):
    return str(num).translate(MARATHI_DIGITS)

def extract_title(md_path):
    with open(md_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line.startswith("# "):
                return line[2:].strip()
    return os.path.basename(md_path)

def get_sorted_md_files(directory):
    if not os.path.exists(directory):
        return []
    files = [
        os.path.join(directory, f)
        for f in os.listdir(directory)
        if f.endswith(".md") and f != "README.md"
    ]
    return sorted(files)

def build_subfolder_readme(grantha, sub_dir, sub_name):
    md_files = get_sorted_md_files(sub_dir)
    sub_num = sub_name.split("-")[-1]
    marathi_num = to_marathi_num(int(sub_num))
    lines = [
        f"# {grantha['title']} – {grantha['sub_label']} {marathi_num} ({sub_name})",
        "",
        f"**मूळ ग्रंथ:** [{grantha['title']}](../README.md)",
        "",
        "---",
        "",
        "## श्लोक अनुक्रमणिका (Index)",
        ""
    ]
    if not md_files:
        lines.append("*या विभागातील श्लोक लवकरच जोडले जातील.*")
    else:
        for idx, fpath in enumerate(md_files, 1):
            fname = os.path.basename(fpath)
            title = extract_title(fpath)
            lines.append(f"{idx}. **[{title}](./{fname})**")
    lines.extend([
        "",
        "---",
        "*स्वयंचलित अद्ययावत अनुक्रमणिका (Auto-generated by GitHub Actions)*"
    ])
    readme_path = os.path.join(sub_dir, "README.md")
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return md_files

def build_grantha_readme(grantha):
    folder = grantha["folder"]
    os.makedirs(folder, exist_ok=True)
    lines = [
        f"# {grantha['title']}",
        "",
        f"**विषय विभाग:** {grantha['category']}  ",
        f"**परिचय:** {grantha['desc']}",
        "",
        "---",
        "",
        "## संपूर्ण अनुक्रमणिका (Index)",
        ""
    ]
    all_grantha_md_files = []
    if grantha["subfolders"]:
        for sub in grantha["subfolders"]:
            sub_dir = os.path.join(folder, sub)
            os.makedirs(sub_dir, exist_ok=True)
            sub_files = build_subfolder_readme(grantha, sub_dir, sub)
            all_grantha_md_files.extend(sub_files)
            sub_num = to_marathi_num(int(sub.split("-")[-1]))
            count_text = f"({to_marathi_num(len(sub_files))} भाग उपलब्ध)" if sub_files else "(लवकरच येत आहे)"
            lines.append(f"### [{grantha['sub_label']} {sub_num} (`{sub}`)](./{sub}/README.md) {count_text}")
            for fpath in sub_files:
                rel_path = f"./{sub}/{os.path.basename(fpath)}"
                title = extract_title(fpath)
                lines.append(f"- **[{title}]({rel_path})**")
            lines.append("")
    else:
        direct_files = get_sorted_md_files(folder)
        all_grantha_md_files.extend(direct_files)
        if not direct_files:
            lines.append("*या ग्रंथाचे धडे लवकरच जोडले जातील.*")
        else:
            for idx, fpath in enumerate(direct_files, 1):
                fname = os.path.basename(fpath)
                title = extract_title(fpath)
                lines.append(f"{idx}. **[{title}](./{fname})**")

    lines.extend([
        "",
        "---",
        "### महत्त्वाची सूचना (Disclaimer)",
        "> ही माहिती केवळ शैक्षणिक, ऐतिहासिक आणि प्राथमिक आरोग्य साक्षरतेसाठी आहे. कोणताही उपचार करण्यापूर्वी नोंदणीकृत डॉक्टर किंवा तज्ज्ञ वैद्यांचा सल्ला घेणे अनिवार्य आहे.",
        ""
    ])
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return all_grantha_md_files

def build_root_readme(grantha_stats):
    lines = [
        "# रावण रचित संपूर्ण ग्रंथ संग्रह – लोकायुक्त आवृत्ती (मराठी प्रकल्प)",
        "",
        "**दशग्रीव रावणाच्या नावावर प्रसिद्ध असलेल्या सर्व १३ प्राचीन ग्रंथांचे सोप्या, तर्कशुद्ध आणि कृतिशील मराठीत संकलन**",
        "",
        "---",
        "",
        "## प्रकल्पाची वैशिष्ट्ये",
        "- **लोकायुक्त मांडणी:** प्रत्येक श्लोकाचा मूळ संस्कृत पाठ, तीन-टप्प्यांचा विसंगतीविरहित शब्दकोश, सरळ भावार्थ आणि रावण-मंदोदरी संवाद.",
        "- **शतकवार व अध्यायवार सुसूत्र रचना:** मोठ्या ग्रंथांसाठी स्वतंत्र शतक/पटल उप-फोल्डर्स.",
        "- **स्वयंचलित महापुस्तक (Auto-PDF):** सर्व प्रकाशित भाग एकत्र जोडून तयार केलेले संपूर्ण मराठी PDF पुस्तक (`pdf/SAMPURNA_RAVANA_GRANTHA_SANGRAHA.pdf`).",
        "",
        "---",
        "",
        "## संपूर्ण १३ ग्रंथांची मुख्य अनुक्रमणिका (Master Index)",
        ""
    ]
    for g, files in grantha_stats:
        status = f"✅ {to_marathi_num(len(files))} भाग प्रकाशित" if files else "⏳ नियोजित"
        lines.append(f"### [{g['title']}](./{g['folder']}/README.md) — *{status}*")
        lines.append(f"- **विभाग:** {g['category']}")
        lines.append(f"- **वर्णन:** {g['desc']}")
        lines.append("")

    lines.extend([
        "---",
        "## लेखन नियम व प्रकल्प दस्तऐवज",
        "- **[लेखन व शैलीचे कठोर नियम (`AI_RULES_RAVANA.md`)](./AI_RULES_RAVANA.md)**",
        "- **[एकत्रित महापुस्तक (Master Markdown)](./SAMPURNA_RAVANA_GRANTHA_SANGRAHA.md)**",
        ""
    ])
    with open("README.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

def render_pdf(md_text, output_pdf_path, book_title):
    html_body = markdown.markdown(md_text, extensions=["tables", "fenced_code", "toc"])
    full_html = f"""<!DOCTYPE html>
<html lang="mr">
<head>
<meta charset="utf-8">
<title>{book_title}</title>
<style>
  @page {{
    size: A4;
    margin: 20mm 18mm 20mm 18mm;
    @bottom-center {{
      content: "पान " counter(page) " / " counter(pages);
      font-family: 'Noto Sans Devanagari', sans-serif;
      font-size: 9pt;
      color: #555;
    }}
    @top-right {{
      content: "{book_title}";
      font-family: 'Noto Sans Devanagari', sans-serif;
      font-size: 8.5pt;
      color: #777;
    }}
  }}
  body {{
    font-family: 'Noto Sans Devanagari', sans-serif;
    font-size: 11pt;
    line-height: 1.65;
    color: #1a1a1a;
  }}
  .cover-page {{
    text-align: center;
    padding-top: 90mm;
    page-break-after: always;
  }}
  .cover-title {{
    font-size: 26pt;
    font-weight: bold;
    color: #2c3e50;
    margin-bottom: 12pt;
  }}
  .cover-subtitle {{
    font-size: 14pt;
    color: #555;
    margin-bottom: 24pt;
  }}
  h1 {{
    font-size: 17pt;
    color: #1b4f72;
    border-bottom: 2px solid #1b4f72;
    padding-bottom: 4pt;
    page-break-before: always;
    break-after: avoid;
  }}
  h2 {{
    font-size: 13.5pt;
    color: #283747;
    margin-top: 14pt;
    break-after: avoid;
  }}
  h3 {{
    font-size: 11.5pt;
    color: #1f618d;
    break-after: avoid;
  }}
  blockquote {{
    background: #f8f9f9;
    border-left: 4px solid #2e86c1;
    padding: 8pt 12pt;
    margin: 10pt 0;
    break-inside: avoid;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 12pt 0;
    font-size: 10pt;
    break-inside: avoid;
  }}
  th, td {{
    border: 1px solid #bdc3c7;
    padding: 6pt 8pt;
    text-align: left;
  }}
  th {{
    background-color: #ebf5fb;
    font-weight: bold;
  }}
  ul, ol {{
    margin-top: 4pt;
    margin-bottom: 10pt;
  }}
  li {{
    margin-bottom: 4pt;
  }}
</style>
</head>
<body>
  <div class="cover-page">
    <div class="cover-title">{book_title}</div>
    <div class="cover-subtitle">लोकायुक्त आवृत्ती – सोप्या व तर्कशुद्ध मराठीत सखोल संकलन</div>
    <p>सर्वांसाठी मोफत ज्ञान व आरोग्य साक्षरता प्रकल्प</p>
  </div>
  {html_body}
</body>
</html>"""
    HTML(string=full_html).write_pdf(output_pdf_path)

def main():
    os.makedirs("pdf", exist_ok=True)
    grantha_stats = []
    master_md_sections = [
        "# रावण रचित संपूर्ण ग्रंथ संग्रह – लोकायुक्त आवृत्ती (संपूर्ण महासंकलन)",
        "",
        "---",
        ""
    ]

    for g in GRANTHAS:
        files = build_grantha_readme(g)
        grantha_stats.append((g, files))

        if files:
            grantha_md_parts = []
            for fpath in files:
                with open(fpath, "r", encoding="utf-8") as f:
                    grantha_md_parts.append(f.read().strip())
            combined_grantha_md = "\n\n---\n\n".join(grantha_md_parts)
            grantha_pdf = os.path.join("pdf", f"{g['folder']}.pdf")
            render_pdf(combined_grantha_md, grantha_pdf, g["title"])
            print(f"[OK] Generated {grantha_pdf}")

            if g["subfolders"]:
                for sub in g["subfolders"]:
                    sub_dir = os.path.join(g["folder"], sub)
                    sub_files = get_sorted_md_files(sub_dir)
                    if sub_files:
                        sub_parts = []
                        for sf in sub_files:
                            with open(sf, "r", encoding="utf-8") as f:
                                sub_parts.append(f.read().strip())
                        sub_md = "\n\n---\n\n".join(sub_parts)
                        sub_num = to_marathi_num(int(sub.split("-")[-1]))
                        sub_pdf = os.path.join("pdf", f"{g['folder']}-{sub}.pdf")
                        render_pdf(sub_md, sub_pdf, f"{g['title']} – {g['sub_label']} {sub_num}")
                        print(f"[OK] Generated {sub_pdf}")

            master_md_sections.append(combined_grantha_md)
            master_md_sections.append("\n\n---\n\n")

    build_root_readme(grantha_stats)

    if len(master_md_sections) > 4:
        master_md_text = "\n".join(master_md_sections)
        with open("SAMPURNA_RAVANA_GRANTHA_SANGRAHA.md", "w", encoding="utf-8") as f:
            f.write(master_md_text)
        master_pdf_path = os.path.join("pdf", "SAMPURNA_RAVANA_GRANTHA_SANGRAHA.pdf")
        render_pdf(master_md_text, master_pdf_path, "रावण रचित संपूर्ण ग्रंथ संग्रह – महाग्रंथ")
        print(f"[OK] Generated Master Book: {master_pdf_path}")

if __name__ == "__main__":
    main()
