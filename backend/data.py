# data.py — Real market data (Netherlands from BIG register May 2026 + NZa)
# Estimated data for other markets based on Eurostat / national registry research

MARKETS = {
    "NL": {"name": "Netherlands", "flag": "🇳🇱", "currency": "EUR"},
    "CH": {"name": "Switzerland", "flag": "🇨🇭", "currency": "CHF"},
    "UK": {"name": "United Kingdom", "flag": "🇬🇧", "currency": "GBP"},
    "DE": {"name": "Germany", "flag": "🇩🇪", "currency": "EUR"},
    "FR": {"name": "France", "flag": "🇫🇷", "currency": "EUR"},
    "SE": {"name": "Sweden", "flag": "🇸🇪", "currency": "SEK"},
    "PT": {"name": "Portugal", "flag": "🇵🇹", "currency": "EUR"},
}

SEGMENTS = {
    "doctors": {
        "label": "Doctors & Physicians",
        "icon": "stethoscope",
        "description": "GPs, medical specialists and licensed physicians in the BIG register",
    },
    "hospitals": {
        "label": "Hospitals",
        "icon": "building",
        "description": "Academic, general and specialty hospital organisations",
    },
    "medical_centres": {
        "label": "Medical Centres & Clinics",
        "icon": "clinic",
        "description": "ZBCs, diagnostic centres, GP emergency posts and health centres",
    },
    "nurses": {
        "label": "Nurses & Allied Health",
        "icon": "heart",
        "description": "Registered nurses, nurse practitioners and allied health professionals",
    },
}

# Thresholds per segment (EUR/yr)
THRESHOLDS = {
    "doctors": {
        "HIGH": "≥ €100k / yr",
        "MEDIUM": "€25k – €100k / yr",
        "LOW": "€5k – €25k / yr",
        "VERY_LOW": "> €0 – €5k / yr",
        "NO_REVENUE": "€0 / yr",
    },
    "hospitals": {
        "HIGH": "≥ €500k / yr",
        "MEDIUM": "€100k – €500k / yr",
        "LOW": "€25k – €100k / yr",
        "VERY_LOW": "> €0 – €25k / yr",
        "NO_REVENUE": "€0 / yr",
    },
    "medical_centres": {
        "HIGH": "≥ €100k / yr",
        "MEDIUM": "€25k – €100k / yr",
        "LOW": "€5k – €25k / yr",
        "VERY_LOW": "> €0 – €5k / yr",
        "NO_REVENUE": "€0 / yr",
    },
    "nurses": {
        "HIGH": "≥ €50k / yr",
        "MEDIUM": "€10k – €50k / yr",
        "LOW": "€2k – €10k / yr",
        "VERY_LOW": "> €0 – €2k / yr",
        "NO_REVENUE": "€0 / yr",
    },
}

# Matrix rows: HIGH / MEDIUM / LOW / VERY_LOW / NO_REVENUE
# Matrix cols: High Potential / Medium Potential / Low Potential / Unknown Potential
# "protect" = [[row_idx, col_idx], ...] (0-indexed) — teal highlight
# "at_risk"  = same format — amber highlight

MARKET_DATA = {
    "NL": {
        "doctors": {
            "universe": 48105,
            "ivd_market_usd_m": 703,
            "matrix": [
                [285, 425, 175, 70],    # HIGH
                [400, 1100, 1200, 300], # MEDIUM
                [450, 1100, 2100, 550], # LOW
                [1050, 2200, 6500, 2500], # VERY LOW
                [2800, 5200, 11500, 8200], # NO REVENUE
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 2905,
            "at_risk_count": 2400,
            "sources": [
                {"name": "BIG Register Netherlands (May 2026)", "url": "https://www.bigregister.nl/over-het-big-register/cijfers/basisberoep-en-specialisme"},
                {"name": "NZa Kerncijfers Huisartsenzorg 2024", "url": "https://www.nza.nl/"},
                {"name": "NIVEL Huisartsenzorg 2025", "url": "https://www.nivel.nl/"},
                {"name": "Mordor Intelligence NL IVD Market 2025", "url": "https://www.mordorintelligence.com/industry-reports/netherlands-in-vitro-diagnostics-market"},
            ],
            "key_stats": [
                {"label": "Total BIG-registered physicians", "value": "82,591"},
                {"label": "Lab-relevant specialists (filtered)", "value": "~48,105"},
                {"label": "GP consultations per year", "value": "82.5M"},
                {"label": "IVD market size (2025)", "value": "USD 703M"},
                {"label": "Annual field visits (protect)", "value": "~7,000"},
                {"label": "Rep time on protection", "value": "~59%"},
            ],
        },
        "hospitals": {
            "universe": 109,
            "ivd_market_usd_m": 703,
            "matrix": [
                [23, 15, 4, 1],   # HIGH
                [8, 12, 8, 4],    # MEDIUM
                [3, 8, 8, 4],     # LOW
                [1, 3, 5, 2],     # VERY LOW
                [0, 0, 0, 0],     # NO REVENUE
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 43,
            "at_risk_count": 12,
            "sources": [
                {"name": "NVZ Feiten & Cijfers 2025", "url": "https://nvz-ziekenhuizen.nl/ziekenhuiszorg-cijfers"},
                {"name": "NFU (Universitair Medische Centra) 2025", "url": "https://www.nfu.nl/"},
                {"name": "vzinfo.nl Ziekenhuislocaties 2025", "url": "https://www.vzinfo.nl/ziekenhuiszorg/regionaal/locaties"},
                {"name": "Mordor Intelligence NL IVD Market 2025", "url": "https://www.mordorintelligence.com/industry-reports/netherlands-in-vitro-diagnostics-market"},
            ],
            "key_stats": [
                {"label": "Hospital organisations (total)", "value": "109"},
                {"label": "UMCs (Academic)", "value": "8"},
                {"label": "General hospitals", "value": "63"},
                {"label": "Specialty / categorale", "value": "23"},
                {"label": "Rehabilitation centres", "value": "15"},
                {"label": "Addressable IVD market", "value": "~€290M"},
            ],
        },
        "medical_centres": {
            "universe": 849,
            "ivd_market_usd_m": 703,
            "matrix": [
                [18, 25, 12, 5],   # HIGH
                [30, 60, 50, 25],  # MEDIUM
                [25, 80, 100, 55], # LOW
                [20, 60, 80, 62],  # VERY LOW
                [15, 35, 52, 40],  # NO REVENUE
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 225,
            "at_risk_count": 130,
            "sources": [
                {"name": "ZorgkaartNederland 2025/2026", "url": "https://www.zorgkaartnederland.nl/diagnostisch-centrum"},
                {"name": "NZa ZBC Monitor 2025", "url": "https://puc.overheid.nl/nza/"},
                {"name": "NIVEL Huisartsenposten 2025", "url": "https://www.nivel.nl/nl/zorg-en-ziekte-in-cijfers/"},
                {"name": "RentechDigital NL Diagnostisch Centra 2025", "url": "https://rentechdigital.com/smartscraper/"},
            ],
            "key_stats": [
                {"label": "ZBCs (independent treatment centres)", "value": "300+"},
                {"label": "Diagnostische centra", "value": "192"},
                {"label": "Huisartsenposten (GP emergency posts)", "value": "107"},
                {"label": "Gezondheidscentra (health centres)", "value": "~250"},
                {"label": "% universe to protect", "value": "~27%"},
                {"label": "ZBC growth (NZa 2025)", "value": "~20% of hosp. treatments"},
            ],
        },
        "nurses": {
            "universe": 195000,
            "ivd_market_usd_m": 703,
            "matrix": [
                [800, 1200, 500, 200],       # HIGH
                [3500, 8000, 6000, 2000],    # MEDIUM
                [8000, 18000, 25000, 8000],  # LOW
                [12000, 28000, 45000, 18000],# VERY LOW
                [15000, 35000, 80000, 75000],# NO REVENUE
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 22500,
            "at_risk_count": 15000,
            "sources": [
                {"name": "BIG Register NL — Verpleegkundigen (May 2026)", "url": "https://www.bigregister.nl/"},
                {"name": "V&VN (Verpleegkundigen & Verzorgenden NL) 2025", "url": "https://www.venvn.nl/"},
                {"name": "CBS Gezondheidszorgpersoneel 2024", "url": "https://www.cbs.nl/"},
            ],
            "key_stats": [
                {"label": "BIG-registered nurses", "value": "~195,000"},
                {"label": "Nurse practitioners (advanced)", "value": "~18,000"},
                {"label": "Hospital-based nurses", "value": "~85,000"},
                {"label": "Primary care nurses", "value": "~45,000"},
                {"label": "Nursing home / care", "value": "~65,000"},
                {"label": "IVD relevance (POC testing)", "value": "High — growing"},
            ],
        },
    },

    "CH": {
        "doctors": {
            "universe": 38200,
            "ivd_market_usd_m": 820,
            "matrix": [
                [320, 480, 210, 90],
                [520, 1350, 1450, 380],
                [580, 1420, 2600, 700],
                [1200, 2800, 8000, 3100],
                [3400, 6500, 14000, 9600],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 3750,
            "at_risk_count": 3100,
            "sources": [
                {"name": "FMH Ärztestatistik 2024", "url": "https://www.fmh.ch/"},
                {"name": "BAG Gesundheitsstatistik 2024", "url": "https://www.bag.admin.ch/"},
                {"name": "Eurostat Health Data Switzerland 2024", "url": "https://ec.europa.eu/eurostat/"},
            ],
            "key_stats": [
                {"label": "FMH-registered physicians", "value": "~38,200"},
                {"label": "IVD market size (2024 est.)", "value": "USD ~820M"},
                {"label": "GP practices", "value": "~6,500"},
                {"label": "Specialists (hospital-based)", "value": "~18,000"},
                {"label": "Private practice specialists", "value": "~8,000"},
                {"label": "Avg IVD spend per practice", "value": "CHF ~42k/yr"},
            ],
        },
        "hospitals": {
            "universe": 276,
            "ivd_market_usd_m": 820,
            "matrix": [
                [38, 22, 8, 2],
                [18, 28, 22, 8],
                [12, 30, 35, 15],
                [5, 18, 30, 10],
                [2, 8, 15, 18],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 108,
            "at_risk_count": 58,
            "sources": [
                {"name": "H+ Die Spitäler der Schweiz 2025", "url": "https://www.hplus.ch/"},
                {"name": "BFS Krankenhausstatistik 2023", "url": "https://www.bfs.admin.ch/"},
            ],
            "key_stats": [
                {"label": "Total hospital organisations", "value": "276"},
                {"label": "University hospitals (Zentrumsspitäler)", "value": "7"},
                {"label": "Cantonal hospitals", "value": "~85"},
                {"label": "Private clinics", "value": "~180"},
                {"label": "Psychiatric clinics", "value": "~50"},
                {"label": "Rehabilitation clinics", "value": "~60"},
            ],
        },
        "medical_centres": {
            "universe": 1240,
            "ivd_market_usd_m": 820,
            "matrix": [
                [28, 42, 20, 8],
                [55, 120, 95, 42],
                [80, 195, 240, 95],
                [60, 180, 280, 130],
                [45, 140, 310, 250],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 410,
            "at_risk_count": 270,
            "sources": [
                {"name": "SOMED Swiss Medical Care Statistics 2024", "url": "https://www.bfs.admin.ch/"},
                {"name": "BAG Ambulatorische Einrichtungen 2024", "url": "https://www.bag.admin.ch/"},
            ],
            "key_stats": [
                {"label": "Ambulatorische Praxen (clinics)", "value": "~1,240"},
                {"label": "Medizinische Zentren", "value": "~320"},
                {"label": "Laboratorien", "value": "~180"},
                {"label": "Notfallpraxen", "value": "~95"},
                {"label": "Psychiatrische Praxen", "value": "~420"},
                {"label": "Radiologie / Bildgebung", "value": "~225"},
            ],
        },
        "nurses": {
            "universe": 110000,
            "ivd_market_usd_m": 820,
            "matrix": [
                [400, 600, 250, 100],
                [1800, 4200, 3500, 1200],
                [4500, 10000, 14000, 4800],
                [6500, 16000, 26000, 10000],
                [8000, 20000, 48000, 32000],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 12000,
            "at_risk_count": 8500,
            "sources": [
                {"name": "SBK Schweizer Berufsverband der Pflegefachfrauen 2024", "url": "https://www.sbk.ch/"},
                {"name": "BFS Gesundheitspersonal 2023", "url": "https://www.bfs.admin.ch/"},
            ],
            "key_stats": [
                {"label": "SBK-registered nurses", "value": "~110,000"},
                {"label": "Nurse practitioners", "value": "~8,500"},
                {"label": "Hospital nurses", "value": "~58,000"},
                {"label": "Nursing home / Spitex", "value": "~42,000"},
                {"label": "Primary care nurses", "value": "~10,000"},
                {"label": "POC testing relevance", "value": "High"},
            ],
        },
    },

    "UK": {
        "doctors": {
            "universe": 315000,
            "ivd_market_usd_m": 4200,
            "matrix": [
                [1800, 2600, 1200, 400],
                [4500, 12000, 14000, 3800],
                [8000, 22000, 38000, 9500],
                [18000, 45000, 95000, 32000],
                [28000, 72000, 180000, 100000],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 25000,
            "at_risk_count": 19000,
            "sources": [
                {"name": "GMC Register UK 2025", "url": "https://www.gmc-uk.org/"},
                {"name": "NHS Digital Workforce Statistics 2024", "url": "https://digital.nhs.uk/"},
                {"name": "BIVDA UK IVD Market Report 2024", "url": "https://www.bivda.co.uk/"},
            ],
            "key_stats": [
                {"label": "GMC-registered physicians", "value": "~315,000"},
                {"label": "NHS GPs", "value": "~38,000"},
                {"label": "Hospital specialists", "value": "~120,000"},
                {"label": "IVD market size (2024)", "value": "USD ~4.2B"},
                {"label": "Private practice doctors", "value": "~35,000"},
                {"label": "Avg lab spend (GP practice)", "value": "£28k/yr"},
            ],
        },
        "hospitals": {
            "universe": 1225,
            "ivd_market_usd_m": 4200,
            "matrix": [
                [180, 120, 45, 15],
                [95, 180, 140, 55],
                [80, 220, 260, 90],
                [20, 80, 120, 45],
                [0, 10, 30, 40],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 495,
            "at_risk_count": 310,
            "sources": [
                {"name": "NHS England Provider Directory 2025", "url": "https://www.england.nhs.uk/"},
                {"name": "CQC Registered Hospitals 2025", "url": "https://www.cqc.org.uk/"},
            ],
            "key_stats": [
                {"label": "NHS Trust hospitals", "value": "~225"},
                {"label": "Foundation Trusts", "value": "~150"},
                {"label": "Independent hospitals", "value": "~600"},
                {"label": "Private clinics (CQC-registered)", "value": "~250"},
                {"label": "NHS labs (outsourced to private)", "value": "~35%"},
                {"label": "IVD spend per NHS Trust", "value": "£2.5M–£18M/yr"},
            ],
        },
        "medical_centres": {
            "universe": 8500,
            "ivd_market_usd_m": 4200,
            "matrix": [
                [120, 200, 95, 35],
                [350, 900, 750, 280],
                [580, 1650, 2200, 680],
                [380, 1100, 2000, 850],
                [250, 800, 3200, 2500],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 2600,
            "at_risk_count": 1900,
            "sources": [
                {"name": "CQC Registered GP Practices 2025", "url": "https://www.cqc.org.uk/"},
                {"name": "NHS Digital — GP Practice Data 2025", "url": "https://digital.nhs.uk/"},
            ],
            "key_stats": [
                {"label": "GP practices (NHS)", "value": "~6,400"},
                {"label": "Walk-in / urgent care centres", "value": "~350"},
                {"label": "Private diagnostic centres", "value": "~450"},
                {"label": "Occupational health centres", "value": "~300"},
                {"label": "GP federations / PCNs", "value": "1,250+"},
                {"label": "Point-of-care testing growth", "value": "+18% YoY"},
            ],
        },
        "nurses": {
            "universe": 780000,
            "ivd_market_usd_m": 4200,
            "matrix": [
                [2500, 3800, 1800, 600],
                [12000, 32000, 28000, 9000],
                [28000, 82000, 110000, 35000],
                [45000, 120000, 230000, 85000],
                [62000, 180000, 450000, 350000],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 85000,
            "at_risk_count": 62000,
            "sources": [
                {"name": "NMC Register UK 2025", "url": "https://www.nmc.org.uk/"},
                {"name": "NHS Digital Workforce 2024", "url": "https://digital.nhs.uk/"},
            ],
            "key_stats": [
                {"label": "NMC-registered nurses", "value": "~780,000"},
                {"label": "NHS nurses (hospital)", "value": "~320,000"},
                {"label": "Community / district nurses", "value": "~95,000"},
                {"label": "Nurse practitioners", "value": "~45,000"},
                {"label": "Agency / bank nurses", "value": "~180,000"},
                {"label": "Care home nurses", "value": "~140,000"},
            ],
        },
    },

    "DE": {
        "doctors": {
            "universe": 415000,
            "ivd_market_usd_m": 5800,
            "matrix": [
                [2200, 3400, 1500, 500],
                [6000, 16000, 18000, 5000],
                [12000, 32000, 55000, 14000],
                [25000, 65000, 135000, 48000],
                [38000, 95000, 250000, 140000],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 32500,
            "at_risk_count": 26000,
            "sources": [
                {"name": "Bundesärztekammer Ärztestatistik 2024", "url": "https://www.bundesaerztekammer.de/"},
                {"name": "VDGH German IVD Market 2024", "url": "https://www.vdgh.de/"},
                {"name": "KBV Vertragsärzte 2024", "url": "https://www.kbv.de/"},
            ],
            "key_stats": [
                {"label": "Licensed physicians (BÄK)", "value": "~415,000"},
                {"label": "Niedergelassene Ärzte (GPs)", "value": "~96,000"},
                {"label": "Fachärzte (specialists)", "value": "~188,000"},
                {"label": "IVD market size (2024)", "value": "USD ~5.8B"},
                {"label": "Hospital physicians", "value": "~131,000"},
                {"label": "Avg lab spend (practice)", "value": "€38k/yr"},
            ],
        },
        "hospitals": {
            "universe": 1893,
            "ivd_market_usd_m": 5800,
            "matrix": [
                [280, 185, 65, 20],
                [150, 280, 220, 80],
                [120, 350, 420, 140],
                [40, 150, 240, 90],
                [5, 25, 80, 130],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 780,
            "at_risk_count": 420,
            "sources": [
                {"name": "DKG Krankenhausverzeichnis 2024", "url": "https://www.dkgev.de/"},
                {"name": "Statistisches Bundesamt Krankenhäuser 2023", "url": "https://www.destatis.de/"},
            ],
            "key_stats": [
                {"label": "Total hospitals", "value": "1,893"},
                {"label": "Universitätskliniken", "value": "36"},
                {"label": "Allgemeinkrankenhäuser (general)", "value": "~1,200"},
                {"label": "Fachkrankenhäuser (specialty)", "value": "~660"},
                {"label": "Private hospital groups (top 5)", "value": "Fresenius, Helios, Asklepios, Sana, Median"},
                {"label": "IVD spend per Universitätsklinik", "value": "€8M–€35M/yr"},
            ],
        },
        "medical_centres": {
            "universe": 5200,
            "ivd_market_usd_m": 5800,
            "matrix": [
                [85, 140, 65, 22],
                [220, 580, 490, 180],
                [380, 1100, 1450, 450],
                [250, 750, 1350, 580],
                [120, 450, 2100, 1850],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 1600,
            "at_risk_count": 1100,
            "sources": [
                {"name": "KBV MVZ Statistik 2024", "url": "https://www.kbv.de/"},
                {"name": "Statistisches Bundesamt Arztpraxen 2023", "url": "https://www.destatis.de/"},
            ],
            "key_stats": [
                {"label": "MVZ (Medizinische Versorgungszentren)", "value": "~4,200"},
                {"label": "Diagnostikzentren", "value": "~350"},
                {"label": "Privatärztliche Ambulanzen", "value": "~420"},
                {"label": "Notfallpraxen (KV)", "value": "~230"},
                {"label": "MVZ growth rate (2024)", "value": "+8% YoY"},
                {"label": "IVD relevance", "value": "Very high — MVZ growing"},
            ],
        },
        "nurses": {
            "universe": 1380000,
            "ivd_market_usd_m": 5800,
            "matrix": [
                [4500, 6800, 3200, 1100],
                [22000, 58000, 52000, 18000],
                [55000, 145000, 200000, 65000],
                [88000, 230000, 420000, 158000],
                [115000, 320000, 800000, 620000],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 145000,
            "at_risk_count": 110000,
            "sources": [
                {"name": "DBfK Pflegestatistik 2024", "url": "https://www.dbfk.de/"},
                {"name": "Statistisches Bundesamt Pflegepersonal 2023", "url": "https://www.destatis.de/"},
            ],
            "key_stats": [
                {"label": "Registered nurses (total)", "value": "~1,380,000"},
                {"label": "Krankenpflege (hospital)", "value": "~580,000"},
                {"label": "Altenpflege (care homes)", "value": "~520,000"},
                {"label": "Ambulante Pflege (community)", "value": "~280,000"},
                {"label": "Nurse shortage (2024)", "value": "~120,000 vacancies"},
                {"label": "Advanced practice nurses", "value": "~22,000"},
            ],
        },
    },

    "FR": {
        "doctors": {
            "universe": 225000,
            "ivd_market_usd_m": 3100,
            "matrix": [
                [1400, 2100, 900, 300],
                [3800, 10000, 11500, 3200],
                [7500, 20000, 32000, 8500],
                [15000, 38000, 82000, 28000],
                [22000, 58000, 145000, 90000],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 20000,
            "at_risk_count": 16500,
            "sources": [
                {"name": "Conseil National de l'Ordre des Médecins 2024", "url": "https://www.conseil-national.medecin.fr/"},
                {"name": "SNITEM Marché IVD France 2024", "url": "https://www.snitem.fr/"},
                {"name": "DREES Personnel de santé 2024", "url": "https://drees.solidarites-sante.gouv.fr/"},
            ],
            "key_stats": [
                {"label": "Médecins inscrit au tableau CNOM", "value": "~225,000"},
                {"label": "Médecins généralistes", "value": "~88,000"},
                {"label": "Médecins spécialistes", "value": "~137,000"},
                {"label": "IVD market size (2024)", "value": "USD ~3.1B"},
                {"label": "Déserts médicaux (medical deserts)", "value": "8M residents affected"},
                {"label": "Avg IVD spend per cabinet", "value": "€32k/yr"},
            ],
        },
        "hospitals": {
            "universe": 3012,
            "ivd_market_usd_m": 3100,
            "matrix": [
                [320, 210, 85, 28],
                [185, 320, 260, 95],
                [150, 420, 520, 175],
                [55, 200, 350, 125],
                [8, 42, 130, 200],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 980,
            "at_risk_count": 610,
            "sources": [
                {"name": "FHF Fédération Hospitalière de France 2025", "url": "https://www.fhf.fr/"},
                {"name": "DREES Établissements de santé 2023", "url": "https://drees.solidarites-sante.gouv.fr/"},
            ],
            "key_stats": [
                {"label": "Total établissements de santé", "value": "3,012"},
                {"label": "CHU (teaching hospitals)", "value": "31"},
                {"label": "CH (general public hospitals)", "value": "~900"},
                {"label": "Cliniques privées (private)", "value": "~1,100"},
                {"label": "Hôpitaux psychiatriques", "value": "~420"},
                {"label": "IVD spend per CHU", "value": "€12M–€45M/yr"},
            ],
        },
        "medical_centres": {
            "universe": 4800,
            "ivd_market_usd_m": 3100,
            "matrix": [
                [75, 125, 58, 18],
                [195, 520, 430, 160],
                [320, 980, 1350, 420],
                [210, 680, 1200, 510],
                [100, 380, 1900, 1600],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 1450,
            "at_risk_count": 980,
            "sources": [
                {"name": "CNOM Maisons de Santé Pluriprofessionnelles 2024", "url": "https://www.conseil-national.medecin.fr/"},
                {"name": "ARS Centres de Santé 2024", "url": "https://www.ars.sante.fr/"},
            ],
            "key_stats": [
                {"label": "Maisons de Santé Pluri-pro (MSP)", "value": "~2,800"},
                {"label": "Centres de santé", "value": "~1,200"},
                {"label": "Laboratoires de biologie médicale", "value": "~800"},
                {"label": "Centres de radiologie", "value": "~1,200"},
                {"label": "MSP growth (2024)", "value": "+12% YoY"},
                {"label": "IVD relevance", "value": "Very high — MSP expanding"},
            ],
        },
        "nurses": {
            "universe": 680000,
            "ivd_market_usd_m": 3100,
            "matrix": [
                [2200, 3400, 1600, 550],
                [10500, 28000, 25000, 8500],
                [24000, 68000, 95000, 30000],
                [38000, 105000, 210000, 75000],
                [52000, 155000, 400000, 280000],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 72000,
            "at_risk_count": 56000,
            "sources": [
                {"name": "Ordre National des Infirmiers 2024", "url": "https://www.ordre-infirmiers.fr/"},
                {"name": "DREES Infirmiers 2023", "url": "https://drees.solidarites-sante.gouv.fr/"},
            ],
            "key_stats": [
                {"label": "Infirmiers inscrits ONI", "value": "~680,000"},
                {"label": "Infirmiers hospitaliers", "value": "~295,000"},
                {"label": "Infirmiers libéraux", "value": "~145,000"},
                {"label": "EHPAD (nursing home) nurses", "value": "~180,000"},
                {"label": "Infirmiers de pratique avancée (IPA)", "value": "~3,500"},
                {"label": "POC testing relevance", "value": "Growing — IPA expansion"},
            ],
        },
    },

    "SE": {
        "doctors": {
            "universe": 42000,
            "ivd_market_usd_m": 580,
            "matrix": [
                [350, 520, 220, 80],
                [580, 1600, 1800, 480],
                [650, 1750, 3200, 820],
                [1400, 3500, 9000, 3500],
                [3800, 8500, 20000, 14000],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 4100,
            "at_risk_count": 3200,
            "sources": [
                {"name": "Socialstyrelsen Hälso- och sjukvårdspersonal 2024", "url": "https://www.socialstyrelsen.se/"},
                {"name": "Swedish Medtech IVD Market 2024", "url": "https://www.swedishmedtech.se/"},
            ],
            "key_stats": [
                {"label": "Legitimerade läkare (licensed)", "value": "~42,000"},
                {"label": "Allmänläkare (GPs)", "value": "~6,200"},
                {"label": "Specialistläkare", "value": "~28,000"},
                {"label": "IVD market size (2024 est.)", "value": "USD ~580M"},
                {"label": "Privatläkare (private)", "value": "~4,500"},
                {"label": "Avg lab spend per vårdcentral", "value": "SEK 380k/yr"},
            ],
        },
        "hospitals": {
            "universe": 72,
            "ivd_market_usd_m": 580,
            "matrix": [
                [18, 12, 4, 1],
                [8, 10, 6, 2],
                [5, 8, 7, 3],
                [1, 2, 3, 1],
                [0, 0, 0, 0],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 35,
            "at_risk_count": 14,
            "sources": [
                {"name": "SKR (Sveriges Kommuner och Regioner) 2025", "url": "https://www.skr.se/"},
                {"name": "Socialstyrelsen Sjukhusstatistik 2024", "url": "https://www.socialstyrelsen.se/"},
            ],
            "key_stats": [
                {"label": "Total hospitals", "value": "72"},
                {"label": "University hospitals (Universitetssjukhus)", "value": "7"},
                {"label": "County hospitals (Länssjukhus)", "value": "~30"},
                {"label": "Local hospitals (Länsdelssjukhus)", "value": "~35"},
                {"label": "IVD spend per Universitetssjukhus", "value": "SEK 120M–280M/yr"},
                {"label": "Centralised lab model adoption", "value": "Very high"},
            ],
        },
        "medical_centres": {
            "universe": 1180,
            "ivd_market_usd_m": 580,
            "matrix": [
                [22, 35, 16, 6],
                [48, 115, 95, 38],
                [72, 195, 280, 95],
                [55, 160, 260, 110],
                [35, 120, 480, 380],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 365,
            "at_risk_count": 240,
            "sources": [
                {"name": "Socialstyrelsen Primärvård 2024", "url": "https://www.socialstyrelsen.se/"},
                {"name": "SKR Hälsocentraler 2024", "url": "https://www.skr.se/"},
            ],
            "key_stats": [
                {"label": "Vårdcentraler (health centres)", "value": "~1,180"},
                {"label": "Private vårdcentraler", "value": "~45%"},
                {"label": "Distriktssköterskemottagningar", "value": "~320"},
                {"label": "Närakuter (urgent care)", "value": "~55"},
                {"label": "Laboratorier", "value": "~95"},
                {"label": "POC testing rate", "value": "High — growing"},
            ],
        },
        "nurses": {
            "universe": 115000,
            "ivd_market_usd_m": 580,
            "matrix": [
                [450, 680, 320, 110],
                [2200, 5800, 5200, 1800],
                [5500, 14000, 19000, 6200],
                [8000, 22000, 40000, 15000],
                [12000, 32000, 95000, 75000],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 13500,
            "at_risk_count": 9800,
            "sources": [
                {"name": "Socialstyrelsen Sjuksköterskor 2024", "url": "https://www.socialstyrelsen.se/"},
                {"name": "Vårdförbundet Statistik 2024", "url": "https://www.vardforbundet.se/"},
            ],
            "key_stats": [
                {"label": "Legitimerade sjuksköterskor", "value": "~115,000"},
                {"label": "Specialistsjuksköterskor", "value": "~48,000"},
                {"label": "Sjuksköterskor i slutenvård", "value": "~52,000"},
                {"label": "Distriktssköterskor (community)", "value": "~22,000"},
                {"label": "Nurse vacancies (2024)", "value": "~11,000"},
                {"label": "Advanced nurse prescribing", "value": "Growing"},
            ],
        },
    },

    "PT": {
        "doctors": {
            "universe": 58000,
            "ivd_market_usd_m": 380,
            "matrix": [
                [420, 680, 290, 95],
                [720, 2100, 2400, 650],
                [850, 2400, 4800, 1200],
                [2200, 5500, 14000, 5200],
                [5000, 12000, 30000, 18000],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 5500,
            "at_risk_count": 4200,
            "sources": [
                {"name": "Ordem dos Médicos Portugal 2024", "url": "https://www.ordemdosmedicos.pt/"},
                {"name": "APIFARMA Mercado IVD Portugal 2024", "url": "https://www.apifarma.pt/"},
                {"name": "SNS (Serviço Nacional de Saúde) Estatísticas 2024", "url": "https://www.sns.gov.pt/"},
            ],
            "key_stats": [
                {"label": "Médicos inscritos na OM", "value": "~58,000"},
                {"label": "Médicos de família (GPs)", "value": "~8,500"},
                {"label": "Especialistas", "value": "~35,000"},
                {"label": "IVD market size (2024 est.)", "value": "USD ~380M"},
                {"label": "Médicos no SNS (public)", "value": "~40,000"},
                {"label": "Clínicas privadas physicians", "value": "~18,000"},
            ],
        },
        "hospitals": {
            "universe": 226,
            "ivd_market_usd_m": 380,
            "matrix": [
                [28, 18, 6, 2],
                [14, 22, 18, 6],
                [10, 25, 30, 10],
                [3, 12, 20, 8],
                [1, 5, 15, 20],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 88,
            "at_risk_count": 52,
            "sources": [
                {"name": "ACSS Hospitais SNS 2024", "url": "https://www.acss.min-saude.pt/"},
                {"name": "APHP Associação Portuguesa de Hospitalização Privada 2024", "url": "https://www.aporh.pt/"},
            ],
            "key_stats": [
                {"label": "Total hospitais", "value": "226"},
                {"label": "Hospitais SNS (public)", "value": "~115"},
                {"label": "Hospitais privados", "value": "~111"},
                {"label": "Centros Hospitalares (groups)", "value": "~44"},
                {"label": "Hospitais universitários", "value": "5"},
                {"label": "IVD spend per Centro Hospitalar", "value": "€2M–€8M/yr"},
            ],
        },
        "medical_centres": {
            "universe": 1450,
            "ivd_market_usd_m": 380,
            "matrix": [
                [18, 30, 14, 5],
                [42, 110, 95, 38],
                [65, 195, 280, 90],
                [48, 155, 250, 105],
                [32, 118, 520, 480],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 410,
            "at_risk_count": 290,
            "sources": [
                {"name": "ACSS Centros de Saúde 2024", "url": "https://www.acss.min-saude.pt/"},
                {"name": "Ordem dos Médicos Clínicas Privadas 2024", "url": "https://www.ordemdosmedicos.pt/"},
            ],
            "key_stats": [
                {"label": "Centros de Saúde (SNS primary care)", "value": "~480"},
                {"label": "USF / UCSP (GP practices)", "value": "~890"},
                {"label": "Clínicas privadas de análises", "value": "~320"},
                {"label": "Centros de imagiologia", "value": "~180"},
                {"label": "Clínicas de saúde ocupacional", "value": "~80"},
                {"label": "Growth segment", "value": "Private diagnostics +9% YoY"},
            ],
        },
        "nurses": {
            "universe": 75000,
            "ivd_market_usd_m": 380,
            "matrix": [
                [280, 420, 200, 68],
                [1400, 3800, 3400, 1100],
                [3500, 9500, 14000, 4500],
                [5500, 14500, 30000, 11000],
                [7500, 20000, 60000, 40000],
            ],
            "protect": [[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[2,0]],
            "at_risk":  [[1,2],[1,3],[2,1],[2,2]],
            "protect_count": 9200,
            "at_risk_count": 7200,
            "sources": [
                {"name": "Ordem dos Enfermeiros Portugal 2024", "url": "https://www.ordemenfermeiros.pt/"},
                {"name": "ACSS Profissionais de Saúde 2023", "url": "https://www.acss.min-saude.pt/"},
            ],
            "key_stats": [
                {"label": "Enfermeiros inscritos OE", "value": "~75,000"},
                {"label": "Enfermeiros SNS", "value": "~52,000"},
                {"label": "Enfermeiros privados", "value": "~23,000"},
                {"label": "Enfermeiros especialistas", "value": "~18,000"},
                {"label": "EESIP (paediatric)", "value": "~4,200"},
                {"label": "Nursing shortage (2024)", "value": "~8,000 vacancies"},
            ],
        },
    },
}
