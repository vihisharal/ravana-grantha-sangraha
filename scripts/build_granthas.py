#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Auto-Builder Script for 'रावण रचित संपूर्ण ग्रंथ संग्रह – मराठी प्रकल्प'
हे स्क्रिप्ट GitHub Actions द्वारे आपोआप चालवले जाते आणि खालील कामे करते:
1. १३ ग्रंथांसाठी १३ स्वतंत्र फोल्डर्स तयार ठेवते.
2. प्रत्येक फोल्डरमधील प्रत्यक्ष उपलब्ध .md धड्यांचे शीर्षक वाचून त्या फोल्डरचा README.md आपोआप अपडेट करते.
3. मुख्य रिपॉझिटरीचा मास्टर README.md अपडेट करते.
4. प्रत्येक ग्रंथाचे स्वतंत्र मराठी PDF पुस्तक (pdf/<grantha>.pdf) आणि प्रत्येक धड्याचे PDF तयार करते.
"""

import os
import re
import markdown
from weasyprint import HTML

GRANTHA_METADATA = [
    {
        "folder": "01-arkaprakasha",
        "code": "Grantha-01",
        "title_mr": "अर्कप्रकाश (दशशतकात्मक अर्कप्रकाश)",
        "title_en": "Arka Prakasha",
        "category": "आयुर्वेद आणि वनस्पती अर्क चिकित्सा शास्त्र (Distillation Science)",
        "status": "संपूर्ण मूळ ग्रंथ उपलब्ध (१० शतके / १,००० श्लोक)",
        "description": "लंकाधिपती रावण आणि मंदोदरी यांच्या संवादाच्या रूपात रचलेला आयुर्वेदातील 'अर्क कल्पना' (Distillation) यावरील प्रमाणित ग्रंथ.",
    },
    {
        "folder": "02-kumaratantra",
        "code": "Grantha-02",
        "title_mr": "कुमारतंत्र",
        "title_en": "Kumara Tantra",
        "category": "बालरोग आणि गर्भिणी चिकित्सा (Pediatrics & Maternal Care)",
        "status": "संपूर्ण मूळ ग्रंथ उपलब्ध",
        "description": "लहान मुलांचे आजार (बालग्रह), नवजात बालकांची काळजी, औषधी धूपन आणि बालरोग निवारणाचे प्राचीन आयुर्वेदिक शास्त्र.",
    },
    {
        "folder": "03-nadipariksha",
        "code": "Grantha-03",
        "title_mr": "नाडीपरीक्षा",
        "title_en": "Nadi Pariksha",
        "category": "आयुर्वेदिक निदान शास्त्र (Pulse Diagnosis)",
        "status": "संपूर्ण मूळ ग्रंथ उपलब्ध",
        "description": "हाताच्या मनगटावरील नाडी तपासून शरीरातील वात, पित्त आणि कफ या दोषांचे तसेच आजारांचे सूक्ष्म निदान करण्याचे शास्त्र.",
    },
    {
        "folder": "04-ravana-samhita",
        "code": "Grantha-04",
        "title_mr": "रावण संहिता",
        "title_en": "Ravana Samhita",
        "category": "ज्योतिष, वास्तुशास्त्र, आयुर्वेद आणि उपासना महाकोश",
        "status": "प्रमाणित संकलित ग्रंथ उपलब्ध",
        "description": "ज्योतिषशास्त्र, ग्रह-नक्षत्र फलित, वास्तुदोष निवारण, शिवोपासना आणि निवडक वनौषधी प्रयोगांचा विशाल संग्रह.",
    },
    {
        "folder": "05-arun-samhita",
        "code": "Grantha-05",
        "title_mr": "अरुण संहिता",
        "title_en": "Arun Samhita",
        "category": "जन्मकुंडली आणि सामुद्रिक शास्त्र (Astrology & Palmistry)",
        "status": "उपलब्ध व संकलित",
        "description": "सूर्याचा सारथी अरुण आणि लंकाधिपती रावण यांच्या संवादातून उलगडलेले कुंडली व सामुद्रिक शास्त्र.",
    },
    {
        "folder": "06-shiva-tandava-stotra",
        "code": "Grantha-06",
        "title_mr": "शिवतांडव स्तोत्र",
        "title_en": "Shiva Tandava Stotra",
        "category": "स्तोत्र साहित्य आणि काव्यशास्त्र (Sacred Hymn & Poetics)",
        "status": "संपूर्ण मूळ स्तोत्र उपलब्ध (१६ श्लोक)",
        "description": "भगवान शंकराच्या तांडव नृत्याचे आणि दिव्य रूपाचे वर्णन करणारे पंचचामर छंदातील अजरामर संस्कृत काव्य.",
    },
    {
        "folder": "07-uddisha-tantra",
        "code": "Grantha-07",
        "title_mr": "उड्डीशतंत्र",
        "title_en": "Uddisha Tantra",
        "category": "वनौषधी प्रयोग आणि आगम-तंत्र शास्त्र (Herbal & Tantra Lore)",
        "status": "संपूर्ण मूळ ग्रंथ उपलब्ध (१० पटल)",
        "description": "भगवान शिव आणि रावण यांच्या संवादातील १० पटलांचा (अध्यायांचा) प्राचीन ग्रंथ; वनस्पती प्रयोग व उपासना विचार.",
    },
    {
        "folder": "08-dashapatalatmaka-tantra",
        "code": "Grantha-08",
        "title_mr": "दशपटलात्मक तंत्र",
        "title_en": "Dashapatalatmaka Tantra",
        "category": "शैव आगम आणि उपासना पद्धती (Shaiva Upasana)",
        "status": "संकलित संदर्भ उपलब्ध",
        "description": "दहा पटलांमध्ये (विभागांमध्ये) विभागलेली शैव उपासना, ध्यानधारणा आणि आगम पद्धती.",
    },
    {
        "folder": "09-indrajala",
        "code": "Grantha-09",
        "title_mr": "रावण कृत इंद्रजाल",
        "title_en": "Ravana Indrajala",
        "category": "अथर्ववेदमूलक प्राचीन विद्या आणि वनस्पती विज्ञान",
        "status": "संकलित व ऐतिहासिक संदर्भ उपलब्ध",
        "description": "प्राचीन भारतातील कौतुक विद्या, निसर्गविज्ञान आणि वनस्पतींच्या अद्भुत गुणधर्मांचा ऐतिहासिक अभ्यास.",
    },
    {
        "folder": "10-ankaprakasha",
        "code": "Grantha-10",
        "title_mr": "अंकप्रकाश",
        "title_en": "Anka Prakasha",
        "category": "प्राचीन भारतीय संख्याशास्त्र आणि गणित (Numerology & Mathematics)",
        "status": "दुर्मीळ ग्रंथ – संकलित संदर्भ उपलब्ध",
        "description": "प्राचीन भारतीय अंकशास्त्र, संख्यांचे गुणधर्म आणि कालगणनेशी संबंधित संकलित संदर्भ.",
    },
    {
        "folder": "11-prakrit-kamadhenu",
        "code": "Grantha-11",
        "title_mr": "प्राकृत कामधेनु",
        "title_en": "Prakrit Kamadhenu",
        "category": "प्राकृत भाषा व्याकरण (Prakrit Grammar)",
        "status": "दुर्मीळ ग्रंथ – संकलित व व्याकरणिक संदर्भ उपलब्ध",
        "description": "संस्कृतमधून प्राकृत भाषा कशी तयार होते, याचे व्याकरणिक नियम सांगणारा प्राचीन ग्रंथ.",
    },
    {
        "folder": "12-prakrit-lankeshwar",
        "code": "Grantha-12",
        "title_mr": "प्राकृत लंकेश्वर",
        "title_en": "Prakrit Lankeshwar",
        "category": "प्राकृत साहित्यशास्त्र आणि छंदशास्त्र (Prakrit Literature & Poetics)",
        "status": "दुर्मीळ ग्रंथ – संकलित संदर्भ उपलब्ध",
        "description": "प्राकृत काव्याचे अलंकार, छंद आणि साहित्यिक नियमांचे विवेचन करणारा ग्रंथ.",
    },
    {
        "folder": "13-ravaniyam-rigveda-bhashya",
        "code": "Grantha-13",
        "title_mr": "रावणीयम् / ऋग्वेद भाष्य",
        "title_en": "Ravaniyam & Rigveda Bhashya",
        "category": "वेदभाष्य, पदपाठ आणि स्वरशास्त्र (Vedic Phonetics & Commentary)",
        "status": "दुर्मीळ ग्रंथ – प्राचीन टीकाकारांतील संदर्भ उपलब्ध",
        "description": "ऋग्वेदाच्या मंत्रांचा अर्थ, पदपाठ आणि वैदिक स्वरशास्त्रावरील रावणाच्या टीकेचे संकलित संशोधन.",
    },
]

PDF_CSS = """
@page {
    size: A4;
    margin: 20mm 18mm 20mm 18mm;
    @bottom-center {
        content: "रावण रचित संपूर्ण ग्रंथ संग्रह – मराठी प्रकल्प | पान " counter(page) " / " counter(pages);
        font-family: 'Noto Sans Devanagari', 'Lohit Devanagari', sans-serif;
        font-size: 9pt;
        color: #555555;
    }
}
body {
    font-family: 'Noto Sans Devanagari', 'Lohit Devanagari', sans-serif;
    font-size: 11.5pt;
    line-height: 1.75;
    color: #1f2937;
}
h1 {
    color: #7c2d12;
    font-size: 20pt;
    border-bottom: 2px solid #c2410c;
    padding-bottom: 6px;
    margin-top: 10px;
    break-after: avoid;
}
h2 {
    color: #9a3412;
    font-size: 15pt;
    border-bottom: 1px solid #fed7aa;
    padding-bottom: 4px;
    margin-top: 22px;
    break-after: avoid;
}
h3 {
    color: #b45309;
    font-size: 12.5pt;
    margin-top: 16px;
    break-after: avoid;
}
blockquote {
    background-color: #fff7ed;
    border-left: 4px solid #ea580c;
    padding: 10px 14px;
    margin: 12px 0;
    font-style: normal;
    color: #431407;
    break-inside: avoid;
}
table {
    width: 100%;
    border-collapse: collapse;
    margin: 14px 0;
    font-size: 10pt;
    break-inside: avoid;
}
th, td {
    border: 1px solid #cbd5e1;
    padding: 8px 10px;
    text-align: left;
}
th {
    background-color: #ffedd5;
    color: #7c2d12;
    font-weight: bold;
}
tr:nth-child(even) {
    background-color: #f8fafc;
}
hr {
    border: none;
    border-top: 1px solid #e2e8f0;
    margin: 18px 0;
}
.chapter-break {
    page-break-before: always;
}
.disclaimer-box {
    margin-top: 24px;
    padding: 10px 12px;
    background-color: #f1f5f9;
    border: 1px solid #cbd5e1;
    font-size: 9.5pt;
    color: #334155;
    break-inside: avoid;
}
"""


def extract_title_from_md(filepath: str) -> str:
    """Markdown फाईलमधील पहिले मुख्य शीर्षक (# ...) काढते."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                clean = line.strip()
                if clean.startswith("# "):
                    return clean.lstrip("# ").strip()
    except Exception:
        pass
    # शीर्षक न सापडल्यास फाईलचे नाव स्वच्छ करून दाखवते
    base = os.path.splitext(os.path.basename(filepath))[0]
    return base.replace("-", " ").title()


def scan_chapters(folder_path: str) -> list:
    """फोल्डरमधील README.md सोडून इतर सर्व .md फाईल्सची क्रमवार यादी देते."""
    if not os.path.exists(folder_path):
        return []
    files = [
        f for f in os.listdir(folder_path)
        if f.endswith(".md") and f.lower() != "readme.md"
    ]
    files.sort()
    chapters = []
    for fname in files:
        fpath = os.path.join(folder_path, fname)
        title = extract_title_from_md(fpath)
        chapters.append((fname, title, fpath))
    return chapters


def render_markdown_to_pdf(md_text: str, output_pdf_path: str):
    """Markdown मजकुराचे सुंदर मराठी PDF मध्ये रूपांतर करते."""
    html_body = markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "nl2br"]
    )
    full_html = f"""<!DOCTYPE html>
<html lang="mr">
<head>
<meta charset="utf-8">
<style>{PDF_CSS}</style>
</head>
<body>
{html_body}
<div class="disclaimer-box">
<strong>महत्त्वाची वैद्यकीय व शैक्षणिक सूचना (Disclaimer):</strong> या ग्रंथातील माहिती केवळ शैक्षणिक, ऐतिहासिक आणि प्राथमिक आरोग्य साक्षरतेसाठी आहे. कोणताही उपचार करण्यापूर्वी नोंदणीकृत डॉक्टर किंवा तज्ज्ञ वैद्यांचा सल्ला घेणे अनिवार्य आहे.<br>
<em>This is for informational purposes only. For medical advice or diagnosis, consult a professional. AI responses may include mistakes.</em>
</div>
</body>
</html>
"""
    os.makedirs(os.path.dirname(output_pdf_path), exist_ok=True)
    HTML(string=full_html, base_url=os.getcwd()).write_pdf(output_pdf_path)


def build_grantha_readme(grantha: dict, chapters: list) -> str:
    """प्रत्येक ग्रंथाच्या फोल्डरसाठी स्वयंचलित README.md तयार करते."""
    folder = grantha["folder"]
    pdf_book_rel = f"../pdf/{folder}/{folder}-sampurna-grantha.pdf"

    lines = [
        f"# {grantha['code']}: {grantha['title_mr']} ({grantha['title_en']}) 📜",
        "",
        f"**विभाग:** {grantha['category']}  ",
        f"**उपलब्धता स्थिती:** {grantha['status']}  ",
        f"**पूर्ण ग्रंथ PDF डाउनलोड:** [📥 {grantha['title_mr']} (संपूर्ण PDF पुस्तक)]({pdf_book_rel})  ",
        "**मुख्य प्रकल्प:** [रावण रचित संपूर्ण ग्रंथ संग्रह – मुख्य अनुक्रमणिका](../README.md)",
        "",
        "---",
        "",
        "## ग्रंथ परिचय (Introduction)",
        "",
        f"{grantha['description']}",
        "",
        "हा ग्रंथ जनसामान्यांना सहज समजेल अशा **'लोकायुक्त' (सोप्या, प्रवाही आणि संवादरूप मराठी)** भाषेत तयार केला जात आहे.",
        "",
        "---",
        "",
        "## उपलब्ध प्रकरणे (Published Chapters & Auto-PDF)",
        "",
    ]

    if not chapters:
        lines.append("> *या ग्रंथाची प्रकरणे लवकरच जोडली जातील. (या फोल्डरमध्ये नवीन `.md` फाईल अपलोड करताच ही अनुक्रमणिका आणि PDF आपोआप अपडेट होईल.)*")
    else:
        lines.append("| क्र. | प्रकरणाचे नाव (Markdown) | PDF आवृत्ती |")
        lines.append("| :--- | :--- | :--- |")
        for idx, (fname, title, _) in enumerate(chapters, start=1):
            pdf_name = os.path.splitext(fname)[0] + ".pdf"
            pdf_link = f"../pdf/{folder}/{pdf_name}"
            lines.append(f"| {idx:02d} | **[{title}](./{fname})** | [📄 PDF डाउनलोड]({pdf_link}) |")

    lines.extend([
        "",
        "---",
        "",
        "## परवाना आणि वैद्यकीय सूचना (License & Disclaimer)",
        "",
        "* हा प्रकल्प **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)** या मुक्त परवान्याअंतर्गत प्रकाशित आहे.",
        "* यातील आयुर्वेदिक व औषधी माहिती केवळ शैक्षणिक आणि ऐतिहासिक ज्ञानप्रसारासाठी आहे. कोणताही उपचार करण्यापूर्वी नोंदणीकृत डॉक्टर किंवा तज्ज्ञ वैद्यांचा सल्ला घेणे अनिवार्य आहे.",
        "",
        "*This is for informational purposes only. For medical advice or diagnosis, consult a professional. AI responses may include mistakes.*",
        "",
    ])

    return "
".join(lines)


def build_root_readme(grantha_summaries: list) -> str:
    """मुख्य रिपॉझिटरीचा मास्टर README.md तयार करते."""
    lines = [
        "# रावण रचित संपूर्ण ग्रंथ संग्रह – मराठी प्रकल्प (Ravana Grantha Sangraha) 📜🌿",
        "",
        "**दशग्रीव रावण रचित १३ प्राचीन ग्रंथांचे जनसामान्यांना समजणारे ('लोकायुक्त') सोपे मराठी रूपांतर (Auto-Index & Auto-PDF)**",
        "",
        "---",
        "",
        "## प्रकल्पाविषयी (About the Project)",
        "",
        "या ओपन-सोर्स GitHub प्रकल्पामध्ये रावणाच्या नावावर प्रसिद्ध असलेल्या **सर्व १३ ग्रंथांसाठी स्वतंत्र फोल्डर्स** तयार केले आहेत. या रिपॉझिटरीमध्ये **GitHub Actions Auto-Builder** सक्रिय असल्याने, कोणत्याही फोल्डरमध्ये नवीन `.md` प्रकरण अपलोड करताच:",
        "1. त्या ग्रंथाची व मुख्य प्रकल्पाची **अनुक्रमणिका (`README.md`) आपोआप अपडेट** होते.",
        "2. प्रत्येक प्रकरणाची स्वतंत्र **मराठी PDF फाईल** आणि संपूर्ण ग्रंथाचे **एकत्रित PDF पुस्तक** आपोआप तयार होते.",
        "",
        "---",
        "",
        "## १३ ग्रंथांची मुख्य अनुक्रमणिका (Master Index)",
        "",
        "| क्र. | ग्रंथाचे नाव (मराठी व इंग्रजी) | उपलब्ध प्रकरणे | अनुक्रमणिका (Folder) | संपूर्ण ग्रंथ PDF |",
        "| :--- | :--- | :---: | :--- | :--- |",
    ]

    for idx, item in enumerate(grantha_summaries, start=1):
        g = item["meta"]
        count = item["count"]
        folder = g["folder"]
        folder_link = f"[{folder}/README.md](./{folder}/README.md)"
        pdf_link = f"[📥 PDF पुस्तक](./pdf/{folder}/{folder}-sampurna-grantha.pdf)"
        lines.append(
            f"| {idx:02d} | **{g['title_mr']}** ({g['title_en']}) | {count} | {folder_link} | {pdf_link} |"
        )

    lines.extend([
        "",
        "---",
        "",
        "## परवाना आणि वैद्यकीय सूचना (License & Disclaimer)",
        "",
        "हा संपूर्ण प्रकल्प **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)** परवान्याअंतर्गत सर्वांसाठी विनामूल्य खुला आहे.",
        "",
        "*This is for informational purposes only. For medical advice or diagnosis, consult a professional. AI responses may include mistakes.*",
        "",
    ])

    return "
".join(lines)


def main():
    os.makedirs("pdf", exist_ok=True)
    grantha_summaries = []

    for grantha in GRANTHA_METADATA:
        folder = grantha["folder"]
        os.makedirs(folder, exist_ok=True)

        # फोल्डरमधील सर्व प्रकरणे स्कॅन करणे
        chapters = scan_chapters(folder)

        # प्रत्येक प्रकरणाची स्वतंत्र PDF तयार करणे
        combined_md_parts = [
            f"# {grantha['code']}: {grantha['title_mr']} ({grantha['title_en']})",
            f"**विभाग:** {grantha['category']}",
            f"**परिचय:** {grantha['description']}",
            "
---
",
        ]

        if not chapters:
            combined_md_parts.append(
                "## सूचना
या ग्रंथाची प्रकरणे अद्याप अपलोड केलेली नाहीत. प्रकरणे जोडताच संपूर्ण ग्रंथ येथे आपोआप संकलित होईल."
            )
        else:
            for idx, (fname, title, fpath) in enumerate(chapters):
                with open(fpath, "r", encoding="utf-8") as cf:
                    chapter_md = cf.read()

                # वैयक्तिक प्रकरण PDF
                single_pdf_name = os.path.splitext(fname)[0] + ".pdf"
                single_pdf_path = os.path.join("pdf", folder, single_pdf_name)
                render_markdown_to_pdf(chapter_md, single_pdf_path)
                print(f"[PDF] तयार झाले: {single_pdf_path}")

                # एकत्रित ग्रंथ पुस्तकासाठी जोडणे
                if idx > 0:
                    combined_md_parts.append('<div class="chapter-break"></div>
')
                combined_md_parts.append(chapter_md)

        # संपूर्ण ग्रंथाचे एकत्रित PDF पुस्तक तयार करणे
        book_pdf_path = os.path.join("pdf", folder, f"{folder}-sampurna-grantha.pdf")
        render_markdown_to_pdf("

".join(combined_md_parts), book_pdf_path)
        print(f"[BOOK PDF] तयार झाले: {book_pdf_path}")

        # फोल्डरचा README.md अपडेट करणे
        grantha_readme_path = os.path.join(folder, "README.md")
        with open(grantha_readme_path, "w", encoding="utf-8") as rf:
            rf.write(build_grantha_readme(grantha, chapters))
        print(f"[README] अपडेट झाले: {grantha_readme_path}")

        grantha_summaries.append({
            "meta": grantha,
            "count": len(chapters),
        })

    # मुख्य रिपॉझिटरीचा README.md अपडेट करणे
    with open("README.md", "w", encoding="utf-8") as root_f:
        root_f.write(build_root_readme(grantha_summaries))
    print("[ROOT README] अपडेट झाले: README.md")


if __name__ == "__main__":
    main()
