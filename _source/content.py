"""All site content. Edit this file, then run:  python3 _source/build.py

Transcribed from Munna_CV.pdf (22 Nov 2026).
"""

PERSON = {
    "name": "Mohammad Mehedi Hasan Munna",
    "role": "Guest Researcher, North South University",
    "place": "Dhaka, Bangladesh",
    "email": "mohammadmehedi.munna@gmail.com",
    "links": [
        ("GitHub", "https://github.com/munna237"),
        ("LinkedIn", "https://www.linkedin.com/in/munna237"),
        ("ORCID", "https://orcid.org/0009-0000-0860-9337"),
        ("Google Scholar", "https://scholar.google.com/citations?user=1kIGglAAAAAJ"),
        ("Credly badges", "https://www.credly.com/users/mohammad-mehedi-hasan-munna.922d92f8"),
    ],
}

ABOUT = (
    "I am a Computer Science and Engineering researcher and current Guest Researcher at North South "
    "University who enjoys both teaching and discovery. "
    "I am also pursuing an M.Sc. in Computer Science at Jahangirnagar University. I have 20 peer-reviewed publications in medical "
    "imaging, computer vision, and embedded AI, with additional manuscripts in progress alongside "
    "collaborators in the United States, Canada, and at Intel. I aim to help students learn to question, "
    "build, and explore, while continuing research that makes AI useful and trustworthy in real-world "
    "settings, whether as a faculty member or through graduate study."
)

INTERESTS = [
    "Medical Image Analysis", "Computer Vision", "Knowledge Distillation",
    "IoT & Edge AI (TinyML)", "AI Agents & LLM Safety", "Biomedical & Health Informatics",
]

# type: journal | conference | chapter
PUBS = [
    ("journal", 2026, "Munna, M. M. H., Kabir, A. H., Tulona, R. F., Jawad, M. A., Antu, N. H., Mulk, M. M. U., & Chowdhury, A.",
     "Evaluating Centered Kernel Alignment for Frozen-Encoder Selection in Logit-Level Fusion: A Pre-Specified Multi-Domain Study",
     "IEEE Access", "10.1109/ACCESS.2026.3768475", "Early access"),
    ("journal", 2026, "Munna, M. M. H., Kabir, A. H., Tulona, R. F., Zahid, T. B., Antu, N. H., Mulk, M. M. U., & Chowdhury, A.",
     "Does Local Data Beat ImageNet at Laboratory Scale? A Budget-Matched Study of Self-Supervised Pretraining and Near-Duplicate Inflation in Agricultural Vision",
     "IEEE Access", "10.1109/ACCESS.2026.3766783", "Early access"),
    ("journal", 2026, "Munna, M. M. H., Islam, T., Bari, S., Antu, N. H., Kabir, A. H., Tulona, R. F., Islam, A., & Amin, M. A.",
     "TeaLeafDiseaseBD: a high-resolution annotated smartphone image dataset of healthy and diseased tea leaves from Bangladesh",
     "BMC Research Notes", "10.1186/s13104-026-08164-z", "In press"),
    ("journal", 2026, "Munna, M. M. H., Islam, T., Saha, S., Safy, I. H., Bari, S., Rahman, M. M., Akter, R., Akter, J., Antu, N. H., Kabir, A. H., Tulona, R. F., Islam, A., & Amin, M. A.",
     "RiceLeafDiseaseBD: a field-based annotated smartphone image dataset of healthy and diseased rice leaves from Bangladesh",
     "BMC Research Notes", "10.1186/s13104-026-08157-y", "In press"),
    ("journal", 2026, "Munna, M. M. H., Islam, T., Kalam, M. K., Roja, T. K., Ahammed, K. O., Towhid, M. T. B., Safy, I. H., Nusrat, S., Bari, S., Kabir, S. S., Sultana, T., Antu, N. H., Tulona, R. F., & Kabir, A. H.",
     "FloraBD: a field-collected multi-category smartphone image dataset of ornamental, medicinal, and wild flowering plants from Bangladesh for computer vision and biodiversity research",
     "BMC Research Notes", "10.1186/s13104-026-08158-x", "In press"),
    ("journal", 2026, "Munna, M. M. H., Rafi, A. M. C., Sami, M. J. I., Sifat, K. M., Sultana, T., Islam, R. U., Tulona, R. F., & Kabir, A. H.",
     "Self-Supervised Learning for Accelerated MRI: A Critical Review of Paradigms, Trustworthiness, and Translational Challenges",
     "Journal of Magnetic Resonance Imaging", "10.1002/jmri.70618", "In press"),
    ("journal", 2026, "Munna, M. M. H., Kabir, A. H., & Tulona, R. F.",
     "AGRI-KD: A lightweight multi-task framework for rice disease diagnosis with localization and severity quantification",
     "Smart Agricultural Technology, 15, 102550", "10.1016/j.atech.2026.102550", None),
    ("journal", 2026, "Munna, M. M. H., Islam, T., Faruk, O., Tulona, R. F., Sultana, A., et al.",
     "Artificial intelligence for women’s reproductive health: A scoping review of global diagnostic trends, methodological gaps, and a translational research agenda for low-resource settings",
     "PLOS ONE, 21(9), e0358557", "10.1371/journal.pone.0358557", None),
    ("journal", 2026, "Jawad, M. A., Munna, M. M. H., Kabir, A. H., Mulk, M. M. U., & Islam, R. U.",
     "BRIGHT: Broker-Less Residential IoT Gateway Over HTTPS for Transmission",
     "IEEE Access, 14, 138026–138041", "10.1109/ACCESS.2026.3730690", None),
    ("journal", 2026, "Jawad, M. A., Munna, M. M. H., Kabir, A. H., Antu, N. H., & Tulona, R. F.",
     "A Runtime Safety Copilot for AI-Native O-RAN: Predictive Verification and Fail-Safe Enforcement in Near-RT RIC Control Loops",
     "IEEE Access, 14, 63106–63120", "10.1109/ACCESS.2026.3686132", None),
    ("conference", 2026, "Jawad, M. A., Munna, M. M. H., Tulona, R. F., Antu, N. H., & Kabir, A. H.",
     "A Comparative Survey of IoT Platforms: Architecture, Security, and Emerging Trends Toward Distributed Intelligence",
     "2026 8th International Congress on Human-Computer Interaction, Optimization and Robotic Applications (ICHORA), Ankara, Türkiye, pp. 1–8",
     "10.1109/ICHORA69329.2026.11537260", None),
    ("conference", 2026, "Munna, M. M. H., et al.",
     "AI-Assisted PCOS Screening from Ultrasound Using Vision Transformers and Explainable Attention",
     "2026 5th International Conference on Electrical, Computer & Telecommunication Engineering (ICECTE), Rajshahi, Bangladesh, pp. 1–6",
     "10.1109/ICECTE69292.2026.11429340", None),
    ("conference", 2025, "Jawad, M. A., Munna, M. M. H., Antu, N. H., Tulona, R. F., Kabir, A. H., & Islam, A.",
     "Optimized Bandwidth Allocation in Cellular Networks Using Genetic Algorithms and a Historical Stability Index",
     "2025 International Conference on Intelligent Computing and Next Generation Networks (ICNGN), Singapore, pp. 1–5",
     "10.1109/ICNGN67480.2025.11413736", None),
    ("conference", 2025, "Munna, M. M. H., Aman, N., Kabir, S. S., Bari, S., Islam, T., Dhrubo, V., Kabir, A. H., & Tulona, R. F.",
     "Deep Learning for Reliable Healthcare: Insights from Chest X-Ray Prediction",
     "2025 28th International Conference on Computer and Information Technology (ICCIT), pp. 4801–4806",
     "10.1109/ICCIT68739.2025.11491187", None),
    ("conference", 2025, "Munna, M. M. H., Aman, N., Bari, S., Mia, M. S., Kabir, A. H., Tulona, R. F., & Enan, I. I.",
     "Contrastive Representation Learning for Acute Lymphoblastic Leukemia: A SimCLR and EfficientNet-B0 Approach",
     "2025 IEEE International Conference on Signal Processing, Information, Communication and Systems (SPICSCON), pp. 380–385",
     "10.1109/SPICSCON69221.2025.11504078", None),
    ("conference", 2025, "Munna, M. M. H., Aman, N., Saha, S., Islam, T., Nusrat, S., & Das, S. K.",
     "Deep Learning in Cybersecurity: A Hybrid CNN Framework for Multi-Source Malware Detection",
     "2025 International Conference on Quantum Photonics, Artificial Intelligence, and Networking (QPAIN), pp. 1–6",
     "10.1109/QPAIN66474.2025.11171945", None),
    ("conference", 2024, "Munna, M. M. H., Habib, I., Turzo, N. A., Jahan, N., & Nusrat, S.",
     "Automated Diagnosis of Acute Lymphoblastic Leukemia Leveraging EfficientNet and Fastai",
     "2024 27th International Conference on Computer and Information Technology (ICCIT), Cox’s Bazar, Bangladesh, pp. 233–238",
     "10.1109/ICCIT64611.2024.11021950", None),
    ("conference", 2024, "Munna, M. M. H., Habib, I., & Aman, N.",
     "A Novel Hybrid Xception-DenseNet121 Model for Acute Lymphoblastic Leukemia Classification",
     "2024 6th International Conference on Sustainable Technologies for Industry 5.0 (STI), Narayanganj, Bangladesh, pp. 1–6",
     "10.1109/STI64222.2024.10951150", None),
    ("conference", 2024, "Habib, I., Munna, M. M. H., & Aman, N.",
     "Leveraging Hybrid Deep Learning for Effective Multiclass Blood Cancer Detection",
     "2024 International Conference on Recent Progresses in Science, Engineering and Technology (ICRPSET), pp. 1–5",
     "10.1109/ICRPSET64863.2024.10955897", None),
    ("chapter", 2025, "Munna, M. M. H., et al.",
     "Explainable Hybrid Convolutional Networks for Accurate Malaria Diagnosis in Blood Smear Images",
     "Data Science, AI and Applications (ICDSAIA 2025), Communications in Computer and Information Science, vol. 2682, Springer, Cham",
     "10.1007/978-3-032-11352-8_4", None),
]

DATASETS = [
    ("TeaLeafDiseaseBD", "Annotated smartphone images and lesion-level labels of tea leaf diseases from Bangladesh.",
     "Munna, M. M. H., Islam, T., Bari, S., Antu, N. H., Kabir, A. H., Tulona, R. F., Islam, A., & Amin, M. A.",
     "https://doi.org/10.17632/JCVXM4GH7D.1", "doi.org/10.17632/JCVXM4GH7D.1"),
    ("FloraBD", "A field-collected multi-category smartphone image dataset of ornamental, medicinal, and wild flowering plants from Bangladesh for computer vision and biodiversity research.",
     "Munna, M. M. H., Islam, T., Kalam, M. K., Roja, T. K., Ahammed, K. O., Towhid, M. T. B., Kabir, S. S., Safy, I. H., Nusrat, S., Bari, S., et al.",
     "https://data.mendeley.com/datasets/r9whm6nz8n/1", "data.mendeley.com/datasets/r9whm6nz8n/1"),
    ("RiceLeafDiseaseBD", "A field-based annotated smartphone image dataset of healthy and diseased rice leaves from Bangladesh.",
     "Munna, M. M. H., Islam, T., Saha, S., Safy, I. H., Bari, S., Akter, J., Rahman, M. M., Akter, R., Antu, N. H., Kabir, A. H., et al.",
     "https://data.mendeley.com/datasets/86s4jzj2m4/2", "data.mendeley.com/datasets/86s4jzj2m4/2"),
]

EXPERIENCE = [
    ("Guest Researcher", "North South University", "Dhaka, Bangladesh", "Dec 2026 – present", []),
    ("Research Assistant", "North South University", "Dhaka, Bangladesh", "May 2026 – Dec 2026", [
        "Designed and developed IoT-based environmental monitoring solutions, including real-time flood detection and smart agriculture systems.",
        "Conducted applied research in biomedical image analysis, focusing on automated diagnostic workflows and clinical imaging tasks.",
        "Investigated and adapted foundation models alongside custom deep learning algorithms for multi-domain computer vision and sensor-driven applications.",
    ]),
    ("Research Intern", "Center for Computational & Data Sciences (CCDS), Independent University, Bangladesh (IUB)", "Dhaka, Bangladesh", "Dec 2025 – May 2026", [
        "Collected and curated agricultural image datasets, specifically focusing on rice leaf and tea leaf disease corpora.",
        "Performed detailed image annotation and built end-to-end data preprocessing pipelines to prepare structured datasets for training machine learning and AI models.",
    ]),
    ("Tech Course Analyst & Coordinator (Intern)", "ICT Olympiad Bangladesh", "Dhaka, Bangladesh", "Jan 2025 – Jun 2025", [
        "Conducted research and development (R&D) on emerging technology trends and educational needs to design ICT course modules.",
        "Restructured and enhanced technical curriculum content to align with national and international educational standards.",
        "Collaborated across teams of interns and mentors to coordinate program delivery and meet project deadlines.",
    ]),
]

EDUCATION = [
    ("Jahangirnagar University", "M.Sc. in Computer Science", "2026 – present", "In progress"),
    ("East West University, Dhaka, Bangladesh", "B.Sc. in Computer Science and Engineering", "2022 – 2026", "CGPA 3.14 / 4.00"),
    ("Sabujbagh Government College", "Higher Secondary Certificate (HSC)", "2018 – 2020", "GPA 5.00 / 5.00"),
    ("Motijheel Model School & College", "Secondary School Certificate (SSC)", "2016 – 2018", "GPA 5.00 / 5.00"),
]

SERVICE = [
    ("Journal reviewer", "IEEE Access, Array (Elsevier), Pattern Recognition (Elsevier), Image and Vision Computing (Elsevier), and International Journal of Electrical and Computer Engineering (IJECE)"),
    ("Ethics reviewer", "Neural Information Processing Systems (NeurIPS), 2026"),
    ("Advisory board & program committee member", "MICCAI 2026 Workshop on Shape in Medical Imaging (ShapeMI)"),
]

LEADERSHIP = [
    ("Ambassador, International Computer Science Competition", "Sep 2025 – present",
     "Represented the competition across universities and student societies, organizing information sessions and workshops to promote student participation."),
    ("IEEE CS BDC Student Activities Committee", "May 2025 – present",
     "Secretary (Mar 2026 – present); Public Relations Executive (May 2025 – Mar 2026)."),
    ("IEEE Computer Society Bangladesh Chapter Secretariat", "Mar 2026 – present", "Secretary."),
]

SKILLS = [
    ("Programming & tools", "Python, C, Java, PHP, SQL (MySQL), MATLAB, R, LaTeX, Git, GitHub, Google Colab, Kaggle"),
    ("Machine learning & deep learning", "PyTorch, TensorFlow/Keras, fastai, scikit-learn, NumPy, Pandas, SciPy, Matplotlib; Vision Transformers, foundation models, self-supervised, semi-supervised and transfer learning, knowledge distillation, Grad-CAM and attention-based explainability"),
    ("Data science", "Data analysis, statistical modeling, feature engineering, data visualization, dataset curation and annotation"),
    ("Embedded systems & IoT", "ESP32-S3, STM32, Raspberry Pi, TinyML, sensor fusion, circuit design"),
    ("Soft skills", "Teamwork, communication, mentorship, adaptability, problem-solving"),
]

CERTS = [
    ("CS50AI: Introduction to Artificial Intelligence with Python", "edX", "Oct 2025"),
    ("AWS Educate Machine Learning Foundations (training badge)", "Amazon Web Services Training and Certification", "Jun 2025"),
    ("Fundamentals of TinyML (verified certificate)", "edX", None),
    ("AI Engineer for Data Scientists Associate", "DataCamp", None),
    ("Machine Learning and Data Science", "NACTAR", None),
    ("Web Development using PHP & MySQL", None, None),
]

AWARDS = [("Best Intern", "ICT Olympiad Bangladesh, Season 2", "2025")]


# Current positions shown under the name in the sidebar: (title, organisation).
AFFILIATIONS = [
    ("Guest Researcher", "North South University"),
    ("M.Sc. student", "Jahangirnagar University"),
]

LEDE = "I build AI for medical imaging, crop disease and embedded devices."

# ---------------------------------------------------------------------------
# News: newest first. (date label, text). Only month-dated facts from the CV
# for now; replace or extend with real updates.
NEWS = [
    ("Dec 2026", "Became a Guest Researcher at North South University."),
    ("Dec 2026", "Started the M.Sc. in Computer Science at Jahangirnagar University."),
    ("Dec 2026", "Two papers accepted in IEEE Access: one on centered kernel alignment for frozen-encoder selection in logit-level fusion, and one on self-supervised pretraining and near-duplicate inflation in agricultural vision."),
    ("Nov 2026", "Three data papers accepted in BMC Research Notes: RiceLeafDiseaseBD, TeaLeafDiseaseBD and FloraBD."),
    ("May 2026", "Started as a Research Assistant at North South University, working on IoT monitoring systems and biomedical image analysis."),
    ("Mar 2026", "Became Secretary of the IEEE CS BDC Student Activities Committee and of the IEEE Computer Society Bangladesh Chapter Secretariat."),
    ("Dec 2025", "Joined the Center for Computational & Data Sciences at IUB as a Research Intern, building rice and tea leaf disease datasets."),
    ("Oct 2025", "Completed CS50AI: Introduction to Artificial Intelligence with Python (edX)."),
    ("Sep 2025", "Became an Ambassador for the International Computer Science Competition."),
]

# What I'm working on now: (title, one-line description, status).
# Work at North South University (Research Assistant May–Dec 2026, Guest Researcher from Dec 2026).
CURRENT_WORK = [
    ("IoT environmental monitoring", "Real-time flood detection and smart agriculture systems built on embedded sensors.", "Ongoing at NSU"),
    ("Biomedical image analysis", "Automated diagnostic workflows for clinical imaging tasks.", "Ongoing at NSU"),
    ("Foundation models for vision and sensing", "Adapting foundation models alongside custom deep learning models for multi-domain computer vision and sensor-driven applications.", "Ongoing at NSU"),
]

# Titles (exact) of publications to feature on the home page.
SELECTED = [
    "Self-Supervised Learning for Accelerated MRI: A Critical Review of Paradigms, Trustworthiness, and Translational Challenges",
    "AGRI-KD: A lightweight multi-task framework for rice disease diagnosis with localization and severity quantification",
    "Artificial intelligence for women’s reproductive health: A scoping review of global diagnostic trends, methodological gaps, and a translational research agenda for low-resource settings",
]

# ---------------------------------------------------------------------------
# Photo gallery. Put the image in assets/gallery/ and add an entry here.
# Newest first. Keep captions factual: what you did, where, when.
# Example:
#   {"file": "iccit-2025-talk.jpg",
#    "caption": "Presenting “Deep Learning for Reliable Healthcare” at ICCIT 2025",
#    "place": "Dhaka, Bangladesh", "date": "Dec 2025",
#    "tags": ["Paper presentation", "ICCIT 2025"]},
# Entries whose photo is not yet in assets/gallery/ are skipped automatically,
# so upload the photo with exactly this file name and rebuild.
# Captions below come from the earlier version of the site (Aug 2026).
GALLERY = [
    {"file": "icecte-2026.jpg",
     "caption": "Receiving the certificate for presenting “AI-Assisted PCOS Screening from Ultrasound Using Vision Transformers and Explainable Attention” at the 5th International Conference on Electrical, Computer & Telecommunication Engineering (ICECTE 2026)",
     "alt": "Mohammad Mehedi Hasan Munna receiving a conference certificate from two session chairs at ICECTE 2026, RUET",
     "place": "RUET, Rajshahi, Bangladesh",
     "date": "2026",
     "tags": ["Paper presentation", "ICECTE 2026"]},
    {"file": "icdsaia-2025.jpg",
     "caption": "Receiving the certificate of presentation for “Explainable Hybrid Convolutional Networks for Accurate Malaria Diagnosis in Blood Smear Images” at the International Conference on Data Science, AI and Applications (ICDSAIA 2025), from Professor Mo Saraee (University of Salford), Dr Kaveh Kiani and Professor Rajesh Palit (North South University)",
     "alt": "Mohammad Mehedi Hasan Munna receiving a presentation certificate with three guests at ICDSAIA 2025",
     "place": "EATL Innovation Hub",
     "date": "2025",
     "tags": ["Paper presentation", "ICDSAIA 2025"]},
    {"file": "best-intern.jpg",
     "caption": "Receiving the Best Intern Award at the ICT Olympiad Bangladesh Season 2 Grand Finale",
     "alt": "Mohammad Mehedi Hasan Munna receiving an award on stage at the ICT Olympiad Bangladesh Grand Finale",
     "place": "Bangladesh University of Business & Technology",
     "date": "24 May 2025",
     "tags": ["Award", "ICT Olympiad"]},
    {"file": "iccit-2024.jpg",
     "caption": "Presenting “Automated Diagnosis of Acute Lymphoblastic Leukemia Leveraging EfficientNet and Fastai” at the 27th International Conference on Computer and Information Technology (ICCIT 2024)",
     "alt": "Mohammad Mehedi Hasan Munna holding a conference certificate with two ICCIT 2024 officials",
     "place": "Cox’s Bazar, Bangladesh",
     "date": "2024",
     "tags": ["Paper presentation", "ICCIT 2024"]},
    {"file": "sti-2024.jpg",
     "caption": "Receiving the certificate for presenting “A Novel Hybrid Xception-DenseNet121 Model for Acute Lymphoblastic Leukemia Classification” at the 6th International Conference on Sustainable Technologies for Industry 5.0 (STI 2024)",
     "alt": "Mohammad Mehedi Hasan Munna receiving a presentation certificate with four session chairs at STI 2024",
     "place": "Narayanganj, Bangladesh", "date": "2024",
     "tags": ["Paper presentation", "STI 2024"]},
    {"file": "iccit-2025.jpg",
     "caption": "Oral presentation of “Deep Learning for Reliable Healthcare: Insights from Chest X-Ray Prediction” at ICCIT 2025",
     "date": "2025",
     "tags": ["Paper presentation", "ICCIT 2025"]},
    {"file": "ieee-access.jpg",
     "caption": "Journal publication in IEEE Access",
     "date": "2026",
     "tags": ["Publication"]},
    {"file": "lab.jpg",
     "caption": "Research at the MIRA Wing, Center for Computational & Data Sciences, IUB",
     "date": "Dec 2025 – May 2026",
     "tags": ["Research lab"]},
    {"file": "icsc.jpg",
     "caption": "Ambassador for the International Computer Science Competition",
     "date": "Sep 2025",
     "tags": ["Leadership"]},
    {"file": "ieee-workshop.jpg",
     "caption": "Workshop with the IEEE CS BDC Student Activities Committee, as Public Relations Executive",
     "date": "2025",
     "tags": ["Workshop", "IEEE CS BDC"]},
]

# Short venue labels shown as badges next to each publication (al-folio style), keyed by DOI.
VENUE_ABBR = {
    "10.1109/ACCESS.2026.3768475": "IEEE Access",
    "10.1109/ACCESS.2026.3766783": "IEEE Access",
    "10.1186/s13104-026-08157-y": "BMC Res. Notes",
    "10.1186/s13104-026-08164-z": "BMC Res. Notes",
    "10.1186/s13104-026-08158-x": "BMC Res. Notes",
    "10.1002/jmri.70618": "JMRI",
    "10.1016/j.atech.2026.102550": "Smart Agri. Tech.",
    "10.1371/journal.pone.0358557": "PLOS ONE",
    "10.1109/ACCESS.2026.3730690": "IEEE Access",
    "10.1109/ACCESS.2026.3686132": "IEEE Access",
    "10.1109/ICHORA69329.2026.11537260": "ICHORA",
    "10.1109/ICECTE69292.2026.11429340": "ICECTE",
    "10.1109/ICNGN67480.2025.11413736": "ICNGN",
    "10.1109/ICCIT68739.2025.11491187": "ICCIT",
    "10.1109/SPICSCON69221.2025.11504078": "SPICSCON",
    "10.1109/QPAIN66474.2025.11171945": "QPAIN",
    "10.1109/ICCIT64611.2024.11021950": "ICCIT",
    "10.1109/STI64222.2024.10951150": "STI",
    "10.1109/ICRPSET64863.2024.10955897": "ICRPSET",
    "10.1007/978-3-032-11352-8_4": "CCIS",
}

# Article type shown under a paper when it differs from the default for its kind
# ("Journal article", "Conference paper", "Book chapter"), keyed by DOI.
PUB_TYPE = {
    "10.1186/s13104-026-08157-y": "Data Note",
    "10.1186/s13104-026-08164-z": "Data Note",
    "10.1186/s13104-026-08158-x": "Data Note",
}

# People page: mentors and collaborators. Profiles alternate image right/left.
#   name, lines (shown under the photo), bio, photo (file in assets/people/, or None
#   for an initials badge), url (or None), confirmed.
# Only entries with "confirmed": True are published. Ask each person first.
PEOPLE = [
    {"name": "Dr. Raihan Ul Islam",
     "lines": ["Associate Professor", "Dept. of Computer Science & Engineering", "East West University, Bangladesh"],
     "bio": "Co-author on the review of self-supervised learning for accelerated MRI (Journal of Magnetic Resonance Imaging, 2026) and on BRIGHT, a broker-less residential IoT gateway (IEEE Access, 2026).",
     "photo": None, "url": None, "confirmed": True},
    {"name": "Nakib Aman",
     "lines": ["Assistant Professor", "Dept. of Computer Science & Engineering", "Pabna University of Science and Technology"],
     "bio": "Co-author on five conference papers from 2024 and 2025, covering acute lymphoblastic leukemia and blood cancer classification, chest X-ray prediction, and malware detection.",
     "photo": None, "url": None, "confirmed": True},
]
