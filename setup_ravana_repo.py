#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
GitHub Repository Setup Script for 'रावण रचित संपूर्ण ग्रंथ संग्रह – मराठी प्रकल्प'
ही स्क्रिप्ट रावणाच्या १३ ग्रंथांसाठी १३ स्वतंत्र फोल्डर्स आणि प्रत्येक फोल्डरमध्ये
अध्यायवार अनुक्रमणिकेसह (Index) README.md फाईल तयार करते.
"""

import os

GRANTHA_DATA = [
    {
        "folder": "01-arkaprakasha",
        "code": "Grantha-01",
        "title_mr": "अर्कप्रकाश (दशशतकात्मक अर्कप्रकाश)",
        "title_en": "Arka Prakasha",
        "category": "आयुर्वेद आणि वनस्पती अर्क चिकित्सा शास्त्र (Distillation Science)",
        "status": "संपूर्ण मूळ ग्रंथ उपलब्ध (१० शतके / १,००० श्लोक)",
        "description": "लंकाधिपती रावण आणि मंदोदरी यांच्या संवादाच्या रूपात रचलेला आयुर्वेदातील 'अर्क कल्पना' (Distillation) यावरील प्रमाणित ग्रंथ.",
        "chapters": [
            ("01-pratham-shatak-arka-yantra-vidhi.md", "प्रथम शतक: अर्क यंत्र रचना आणि अर्क काढण्याचे शास्त्र"),
            ("02-dwitiya-shatak-vanaspati-phale-arka.md", "द्वितीय शतक: वनस्पती, फुले, फळे आणि मसाल्यांचे अर्क"),
            ("03-tritiya-shatak-dugdha-pranija-arka.md", "तृतीय शतक: दुग्धजन्य व पोषक द्रव्यांचे अर्क"),
            ("04-chaturtha-shatak-dhatu-kshar-arka.md", "चतुर्थ शतक: धातू, खनिजे आणि क्षारांचे अर्क (रसशास्त्र)"),
            ("05-pancham-shatak-rogaghna-arka-chikitsa.md", "पंचम शतक: विविध रोगांवरील 'रोगघ्न अर्क' चिकित्सा"),
            ("06-shashtha-shatak-mishra-rasayana-arka.md", "षष्ठ शतक: मिश्र अर्क, जखम भरणारे आणि रसायन अर्क"),
            ("07-saptam-shatak-netra-stri-balrog-arka.md", "सप्तम शतक: नेत्ररोग, कान-नाक-घसा आणि स्त्री-बालरोग चिकित्सा"),
            ("08-ashtam-shatak-dhupan-sugandhi-prayog.md", "अष्टम शतक: औषधी धूपन (Aromatherapy) आणि विशेष प्रयोग"),
            ("09-navam-shatak-dravyaguna-vargikaran.md", "नवम शतक: वनस्पतींचे गट (गण व वर्ग) आणि गुणधर्म"),
            ("10-dasham-shatak-vishabadha-upasanhar.md", "दशम शतक: विषबाधा उतारे, पथ्य-अपथ्य आणि उपसंहार"),
        ],
    },
    {
        "folder": "02-kumaratantra",
        "code": "Grantha-02",
        "title_mr": "कुमारतंत्र",
        "title_en": "Kumara Tantra",
        "category": "बालरोग आणि गर्भिणी चिकित्सा (Pediatrics & Maternal Care)",
        "status": "संपूर्ण मूळ ग्रंथ उपलब्ध",
        "description": "लहान मुलांचे आजार (बालग्रह), नवजात बालकांची काळजी, औषधी धूपन आणि बालरोग निवारणाचे प्राचीन आयुर्वेदिक शास्त्र.",
        "chapters": [
            ("01-kumaratantra-parichay-navjat-balak-kalji.md", "प्रकरण १: कुमारतंत्र परिचय आणि नवजात बालकांचे संरक्षण"),
            ("02-dwadasa-balagraha-lakshane-chikitsa.md", "प्रकरण २: बारा बालग्रह (संसर्गजन्य विकार) लक्षणे व सुरक्षित चिकित्सा"),
            ("03-balrog-aushadhi-dhupan-snan-vidhi.md", "प्रकरण ३: बालकांसाठी औषधी स्नान, लेप आणि जंतुनाशक धूपन विधी"),
            ("04-balak-jwar-pachan-krimi-upchar.md", "प्रकरण ४: लहान मुलांमधील ताप, पचनविकार व कृमी यांवरील उपाय"),
        ],
    },
    {
        "folder": "03-nadipariksha",
        "code": "Grantha-03",
        "title_mr": "नाडीपरीक्षा",
        "title_en": "Nadi Pariksha",
        "category": "आयुर्वेदिक निदान शास्त्र (Pulse Diagnosis)",
        "status": "संपूर्ण मूळ ग्रंथ उपलब्ध",
        "description": "हाताच्या मनगटावरील नाडी तपासून शरीरातील वात, पित्त आणि कफ या दोषांचे तसेच आजारांचे सूक्ष्म निदान करण्याचे शास्त्र.",
        "chapters": [
            ("01-nadipariksha-mulatatve-nadi-sthan.md", "प्रकरण १: नाडीपरीक्षा मूलतत्त्वे, नाडी तपासण्याची योग्य वेळ व पद्धत"),
            ("02-vat-pitta-kapha-nadi-gati-olakh.md", "प्रकरण २: वात (सर्पगती), पित्त (मंडूकगती) आणि कफ (हंसगती) नाडी ओळख"),
            ("03-vividh-ajaranchi-nadi-lakshane.md", "प्रकरण ३: ज्वर, अजीर्ण, पांडुरोग आणि विविध आजारांतील नाडीची लक्षणे"),
            ("04-sadhya-asadhya-nadi-parikshan.md", "प्रकरण ४: साध्य-असाध्य रोग निदान आणि निरोगी व्यक्तीची नाडी"),
        ],
    },
    {
        "folder": "04-ravana-samhita",
        "code": "Grantha-04",
        "title_mr": "रावण संहिता",
        "title_en": "Ravana Samhita",
        "category": "ज्योतिष, वास्तुशास्त्र, आयुर्वेद आणि उपासना महाकोश",
        "status": "प्रमाणित संकलित ग्रंथ उपलब्ध",
        "description": "ज्योतिषशास्त्र, ग्रह-नक्षत्र फलित, वास्तुदोष निवारण, शिवोपासना आणि निवडक वनौषधी प्रयोगांचा विशाल संग्रह.",
        "chapters": [
            ("01-ravana-samhita-parichay-grah-nakshatra.md", "प्रकरण १: रावण संहिता परिचय आणि बारा राशी व नक्षत्र विचार"),
            ("02-kundali-yog-grahashanti-upay.md", "प्रकरण २: जन्मकुंडलीतील प्रमुख योग आणि शास्त्रीय ग्रहशांती उपाय"),
            ("03-vastushastra-gruha-rachana-niyam.md", "प्रकरण ३: रावण संहितेतील वास्तुशास्त्र आणि गृहशांती नियम"),
            ("04-shivopasana-mantra-stotra-sangraha.md", "प्रकरण ४: शिवोपासना पद्धती आणि कल्याणकारी स्तोत्र संग्रह"),
            ("05-ravana-samhita-vanaushadhi-prayog.md", "प्रकरण ५: रावण संहितेतील निवडक आयुर्वेदिक व वनौषधी प्रयोग"),
        ],
    },
    {
        "folder": "05-arun-samhita",
        "code": "Grantha-05",
        "title_mr": "अरुण संहिता",
        "title_en": "Arun Samhita",
        "category": "जन्मकुंडली आणि सामुद्रिक शास्त्र (Astrology & Palmistry)",
        "status": "उपलब्ध व संकलित",
        "description": "सूर्याचा सारथी अरुण आणि लंकाधिपती रावण यांच्या संवादातून उलगडलेले कुंडली व सामुद्रिक शास्त्र.",
        "chapters": [
            ("01-arun-ravana-samvad-parichay.md", "प्रकरण १: अरुण-रावण संवाद परिचय आणि कालगणना शास्त्र"),
            ("02-janmakundali-bhav-phaladesh.md", "प्रकरण २: जन्मकुंडलीतील बारा स्थाने आणि फलादेश नियम"),
            ("03-samudrik-shastra-hastaresha-lakshane.md", "प्रकरण ३: सामुद्रिक शास्त्र आणि हस्तरेषा लक्षण विचार"),
        ],
    },
    {
        "folder": "06-shiva-tandava-stotra",
        "code": "Grantha-06",
        "title_mr": "शिवतांडव स्तोत्र",
        "title_en": "Shiva Tandava Stotra",
        "category": "स्तोत्र साहित्य आणि काव्यशास्त्र (Sacred Hymn & Poetics)",
        "status": "संपूर्ण मूळ स्तोत्र उपलब्ध (१६ श्लोक)",
        "description": "भगवान शंकराच्या तांडव नृत्याचे आणि दिव्य रूपाचे वर्णन करणारे पंचचामर छंदातील अजरामर संस्कृत काव्य.",
        "chapters": [
            ("01-shiva-tandava-stotra-rachana-itihas.md", "प्रकरण १: शिवतांडव स्तोत्राची निर्मिती कथा आणि छंदशास्त्र"),
            ("02-sampurna-shlok-shabdarth-bhavarth.md", "प्रकरण २: संपूर्ण १६ संस्कृत श्लोक, शब्दार्थ आणि रसाळ मराठी भावार्थ"),
            ("03-stotra-pathan-vidhi-kavyasaundarya.md", "प्रकरण ३: स्तोत्र पठण विधी, उच्चारण शास्त्र आणि काव्यसौंदर्य"),
        ],
    },
    {
        "folder": "07-uddisha-tantra",
        "code": "Grantha-07",
        "title_mr": "उड्डीशतंत्र",
        "title_en": "Uddisha Tantra",
        "category": "वनौषधी प्रयोग आणि आगम-तंत्र शास्त्र (Herbal & Tantra Lore)",
        "status": "संपूर्ण मूळ ग्रंथ उपलब्ध (१० पटल)",
        "description": "भगवान शिव आणि रावण यांच्या संवादातील १० पटलांचा (अध्यायांचा) प्राचीन ग्रंथ; वनस्पती प्रयोग व उपासना विचार.",
        "chapters": [
            ("01-uddisha-tantra-parichay-dashapatal.md", "प्रकरण १: उड्डीशतंत्र परिचय आणि १० पटलांचा संरचनात्मक आढावा"),
            ("02-vanaushadhi-kalpa-surakshit-prayog.md", "प्रकरण २: उड्डीशतंत्रातील निवडक वनौषधी कल्प आणि सुरक्षित उपयोग"),
            ("03-mantra-upasana-aitihasik-vishleshan.md", "प्रकरण ३: मंत्रशास्त्र, नियम आणि ऐतिहासिक-सांस्कृतिक विश्लेषण"),
        ],
    },
    {
        "folder": "08-dashapatalatmaka-tantra",
        "code": "Grantha-08",
        "title_mr": "दशपटलात्मक तंत्र",
        "title_en": "Dashapatalatmaka Tantra",
        "category": "शैव आगम आणि उपासना पद्धती (Shaiva Upasana)",
        "status": "संकलित संदर्भ उपलब्ध",
        "description": "दहा पटलांमध्ये (विभागांमध्ये) विभागलेली शैव उपासना, ध्यानधारणा आणि आगम पद्धती.",
        "chapters": [
            ("01-dashapatalatmaka-parichay-shivopasana.md", "प्रकरण १: दशपटलात्मक तंत्र परिचय आणि शैव आगम परंपरा"),
            ("02-dhyan-pranayam-nyas-paddhati.md", "प्रकरण २: ध्यान, प्राणायाम आणि आंतरिक शुद्धीचे शास्त्रीय नियम"),
        ],
    },
    {
        "folder": "09-indrajala",
        "code": "Grantha-09",
        "title_mr": "रावण कृत इंद्रजाल",
        "title_en": "Ravana Indrajala",
        "category": "अथर्ववेदमूलक प्राचीन विद्या आणि वनस्पती विज्ञान",
        "status": "संकलित व ऐतिहासिक संदर्भ उपलब्ध",
        "description": "प्राचीन भारतातील कौतुक विद्या, निसर्गविज्ञान आणि वनस्पतींच्या अद्भुत गुणधर्मांचा ऐतिहासिक अभ्यास.",
        "chapters": [
            ("01-indrajala-atharvaveda-aitihasik-adhava.md", "प्रकरण १: इंद्रजाल विद्येचा अथर्ववेदीय उगम आणि ऐतिहासिक आढावा"),
            ("02-vanaspati-kautuk-prayog-vaidnyanik-drushtikon.md", "प्रकरण २: प्राचीन वनस्पती प्रयोग आणि त्यामागील वैज्ञानिक दृष्टिकोन"),
        ],
    },
    {
        "folder": "10-ankaprakasha",
        "code": "Grantha-10",
        "title_mr": "अंकप्रकाश",
        "title_en": "Anka Prakasha",
        "category": "प्राचीन भारतीय संख्याशास्त्र आणि गणित (Numerology & Mathematics)",
        "status": "दुर्मीळ ग्रंथ – संकलित संदर्भ उपलब्ध",
        "description": "प्राचीन भारतीय अंकशास्त्र, संख्यांचे गुणधर्म आणि कालगणनेशी संबंधित संकलित संदर्भ.",
        "chapters": [
            ("01-ankaprakasha-sankhyashastra-parichay.md", "प्रकरण १: अंकप्रकाश ग्रंथाचा परिचय आणि प्राचीन संख्याशास्त्र"),
            ("02-bharatiya-ankashastra-kalganana-sandarbha.md", "प्रकरण २: भारतीय अंकशास्त्र आणि कालगणनेतील संकलित संदर्भ"),
        ],
    },
    {
        "folder": "11-prakrit-kamadhenu",
        "code": "Grantha-11",
        "title_mr": "प्राकृत कामधेनु",
        "title_en": "Prakrit Kamadhenu",
        "category": "प्राकृत भाषा व्याकरण (Prakrit Grammar)",
        "status": "दुर्मीळ ग्रंथ – संकलित व व्याकरणिक संदर्भ उपलब्ध",
        "description": "संस्कृतमधून प्राकृत भाषा कशी तयार होते, याचे व्याकरणिक नियम सांगणारा प्राचीन ग्रंथ.",
        "chapters": [
            ("01-prakrit-kamadhenu-bhasha-parichay.md", "प्रकरण १: प्राकृत कामधेनु परिचय आणि प्राकृत भाषांचा इतिहास"),
            ("02-sanskrit-to-prakrit-vyakaran-niyam.md", "प्रकरण २: संस्कृतमधून प्राकृत रूपांतरणाचे व्याकरणिक नियम"),
        ],
    },
    {
        "folder": "12-prakrit-lankeshwar",
        "code": "Grantha-12",
        "title_mr": "प्राकृत लंकेश्वर",
        "title_en": "Prakrit Lankeshwar",
        "category": "प्राकृत साहित्यशास्त्र आणि छंदशास्त्र (Prakrit Literature & Poetics)",
        "status": "दुर्मीळ ग्रंथ – संकलित संदर्भ उपलब्ध",
        "description": "प्राकृत काव्याचे अलंकार, छंद आणि साहित्यिक नियमांचे विवेचन करणारा ग्रंथ.",
        "chapters": [
            ("01-prakrit-lankeshwar-sahitya-parichay.md", "प्रकरण १: प्राकृत लंकेश्वर परिचय आणि साहित्यिक पार्श्वभूमी"),
            ("02-prakrit-kavya-alankar-sandarbha.md", "प्रकरण २: प्राचीन टीकाकारांनी उद्धृत केलेले प्राकृत साहित्य संदर्भ"),
        ],
    },
    {
        "folder": "13-ravaniyam-rigveda-bhashya",
        "code": "Grantha-13",
        "title_mr": "रावणीयम् / ऋग्वेद भाष्य",
        "title_en": "Ravaniyam & Rigveda Bhashya",
        "category": "वेदभाष्य, पदपाठ आणि स्वरशास्त्र (Vedic Phonetics & Commentary)",
        "status": "दुर्मीळ ग्रंथ – प्राचीन टीकाकारांतील संदर्भ उपलब्ध",
        "description": "ऋग्वेदाच्या मंत्रांचा अर्थ, पदपाठ आणि वैदिक स्वरशास्त्रावरील रावणाच्या टीकेचे संकलित संशोधन.",
        "chapters": [
            ("01-ravaniyam-rigveda-bhashya-shodh.md", "प्रकरण १: रावणीयम् आणि ऋग्वेद भाष्य – ऐतिहासिक पुरावे व शोध"),
            ("02-vaidik-swarashastra-padapath-yogdan.md", "प्रकरण २: वैदिक स्वरशास्त्र आणि पदपाठ परंपरेतील रावणाचे योगदान"),
        ],
    },
]


def generate_grantha_readme(grantha: dict) -> str:
    """प्रत्येक ग्रंथाच्या फोल्डरसाठी सविस्तर README.md मजकूर तयार करते."""
    lines = [
        f"# {grantha['code']}: {grantha['title_mr']} ({grantha['title_en']}) 📜",
        "",
        f"**विभाग:** {grantha['category']}  ",
        f"**उपलब्धता स्थिती:** {grantha['status']}  ",
        "**मुख्य प्रकल्प:** [रावण रचित संपूर्ण ग्रंथ संग्रह – मराठी प्रकल्प](../README.md)",
        "",
        "---",
        "",
        "## ग्रंथ परिचय (Introduction)",
        "",
        f"{grantha['description']}",
        "",
        "हा ग्रंथ जनसामान्यांना सहज समजेल अशा **'लोकायुक्त' (सोप्या, प्रवाही आणि संवादरूप मराठी)** भाषेत तयार केला जात आहे. प्रत्येक प्रकरणामध्ये मूळ संस्कृत श्लोक / प्रमाणित संदर्भ, शब्दार्थ, सविस्तर मराठी भावार्थ आणि आजच्या काळातील व्यावहारिक व वैज्ञानिक दृष्टिकोन समाविष्ट केला आहे.",
        "",
        "---",
        "",
        "## प्रकरण अनुक्रमणिका (Chapter Index)",
        "",
    ]

    for idx, (filename, chapter_title) in enumerate(grantha["chapters"], start=1):
        lines.append(f"{idx}. **[{chapter_title}](./{filename})**")

    lines.extend([
        "",
        "---",
        "",
        "## प्रकल्प नेव्हिगेशन (Navigation)",
        "",
        "* ⬅️ **[मुख्य प्रकल्प अनुक्रमणिका (सर्व १३ ग्रंथ)](../README.md)**",
        "* 📘 **[लेखन व शैलीचे नियम (AI_RULES_RAVANA.md)](../AI_RULES_RAVANA.md)**",
        "",
        "---",
        "",
        "## परवाना आणि वैद्यकीय/शैक्षणिक सूचना (License & Disclaimer)",
        "",
        "* हा मजकूर **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)** या मुक्त परवान्याअंतर्गत सर्वांसाठी मोफत उपलब्ध आहे.",
        "* यातील आयुर्वेदिक व औषधी माहिती केवळ शैक्षणिक आणि ऐतिहासिक ज्ञानप्रसारासाठी आहे. कोणताही उपचार करण्यापूर्वी नोंदणीकृत डॉक्टर किंवा तज्ज्ञ वैद्यांचा सल्ला घेणे अनिवार्य आहे.",
        "",
        "*This is for informational purposes only. For medical advice or diagnosis, consult a professional. AI responses may include mistakes.*",
        "",
    ])

    return "
".join(lines)


def generate_root_readme(granthas: list) -> str:
    """मुख्य रिपॉझिटरीसाठी मास्टर README.md तयार करते."""
    lines = [
        "# रावण रचित संपूर्ण ग्रंथ संग्रह – मराठी प्रकल्प (Ravana Grantha Sangraha) 📜🌿",
        "",
        "**दशग्रीव रावण रचित १३ प्राचीन ग्रंथांचे जनसामान्यांना समजणारे ('लोकायुक्त') सोपे व प्रमाणित मराठी रूपांतर**",
        "",
        "---",
        "",
        "## प्रकल्पाविषयी (About the Project)",
        "",
        "प्राचीन भारतीय परंपरेत रावणाने रचलेले **१३ प्रमुख ग्रंथ** प्रसिद्ध आहेत. या ओपन-सोर्स GitHub प्रकल्पात प्रत्येक ग्रंथासाठी स्वतंत्र फोल्डर तयार केले असून, त्यामध्ये मूळ संस्कृत श्लोक, सोपा मराठी अनुवाद, रावण-मंदोदरी संवाद शैली आणि आजच्या काळातील शास्त्रीय विवेचन मांडले आहे.",
        "",
        "---",
        "",
        "## १३ ग्रंथांची मुख्य अनुक्रमणिका (Master Index)",
        "",
        "| क्र. | ग्रंथाचे नाव (मराठी व इंग्रजी) | विषय / शास्त्र | फोल्डर व अनुक्रमणिका |",
        "| :--- | :--- | :--- | :--- |",
    ]

    for idx, g in enumerate(granthas, start=1):
        folder_link = f"[{g['folder']}/README.md](./{g['folder']}/README.md)"
        lines.append(f"| {idx:02d} | **{g['title_mr']}** ({g['title_en']}) | {g['category']} | {folder_link} |")

    lines.extend([
        "",
        "---",
        "",
        "## परवाना (Open-Source License)",
        "",
        "हा संपूर्ण प्रकल्प **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)** परवान्याअंतर्गत सर्वांसाठी विनामूल्य खुला आहे.",
        "",
        "*This is for informational purposes only. For medical advice or diagnosis, consult a professional. AI responses may include mistakes.*",
        "",
    ])

    return "
".join(lines)


def main():
    base_dir = "ravana-grantha-sangraha"
    os.makedirs(base_dir, exist_ok=True)

    # 1. मुख्य README.md तयार करणे
    root_readme_path = os.path.join(base_dir, "README.md")
    with open(root_readme_path, "w", encoding="utf-8") as f:
        f.write(generate_root_readme(GRANTHA_DATA))
    print(f"[OK] तयार झाले: {root_readme_path}")

    # 2. प्रत्येक ग्रंथासाठी स्वतंत्र फोल्डर आणि त्यातील README.md तयार करणे
    for grantha in GRANTHA_DATA:
        folder_path = os.path.join(base_dir, grantha["folder"])
        os.makedirs(folder_path, exist_ok=True)

        readme_path = os.path.join(folder_path, "README.md")
        with open(readme_path, "w", encoding="utf-8") as f:
            f.write(generate_grantha_readme(grantha))
        print(f"[OK] तयार झाले: {readme_path}")

    print("\nसर्व १३ ग्रंथांचे फोल्डर्स आणि README.md यशस्वीरित्या तयार झाले आहेत!")


if __name__ == "__main__":
    main()
