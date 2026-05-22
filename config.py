import os

DRAMAS = [
    # ================= HIRU TV =================
    {
        "drama_key": "paata_kurullo",
        "drama_name": "Paata Kurullo (පාට කුරුල්ලෝ)",
        "channel_key": "hiru",
        "channel_name": "HIRU TV",
        "channel_id": "UCOtYyt7W5PmPnwQjWWF_Z-Q",
        "title_keywords": ["Paata Kurullo", "පාට කුරුල්ලෝ"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "akurata_yana_welawe",
        "drama_name": "Akurata Yana Welawe (අකුරට යන වෙලාවේ)",
        "channel_key": "hiru",
        "channel_name": "HIRU TV",
        "channel_id": "UCOtYyt7W5PmPnwQjWWF_Z-Q",
        "title_keywords": ["Akurata Yana Welawe", "අකුරට යන වෙලාවේ"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "ron_soyaa",
        "drama_name": "Ron Soyaa (රොන් සොයා)",
        "channel_key": "hiru",
        "channel_name": "HIRU TV",
        "channel_id": "UCOtYyt7W5PmPnwQjWWF_Z-Q",
        "title_keywords": ["Ron Soyaa", "රොන් සොයා"],
        "schedule_type": "WD",
    },

    {
        "drama_key": "chanchala_rekha",
        "drama_name": "Chanchala Rekha (චංචල රේඛා)",
        "channel_key": "hiru",
        "channel_name": "HIRU TV",
        "channel_id": "UCOtYyt7W5PmPnwQjWWF_Z-Q",
        "title_keywords": ["Chanchala Rekha", "චංචල රේඛා"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "oba_enna_awith_yanna",
        "drama_name": "Oba Enna Awith Yanna (ඔබ එන්න ඇවිත් යන්න)",
        "channel_key": "hiru",
        "channel_name": "HIRU TV",
        "channel_id": "UCOtYyt7W5PmPnwQjWWF_Z-Q",
        "title_keywords": ["Oba Enna Awith Yanna", "ඔබ එන්න ඇවිත් යන්න"],
        "schedule_type": "WE",
    },
    {
        "drama_key": "aththamai_man_oyata_adarei",
        "drama_name": "Aththamai Man Oyata Adarei (ඇත්තමයි මං ඔයාට ආදරෙයි)",
        "channel_key": "hiru",
        "channel_name": "HIRU TV",
        "channel_id": "UCOtYyt7W5PmPnwQjWWF_Z-Q",
        "title_keywords": ["Aththamai Man Oyata Adarei", "ඇත්තමයි මං ඔයාට ආදරෙයි"],
        "schedule_type": "WD",
    },

    # ================= DERANA =================
    {
        "drama_key": "iskole",
        "drama_name": "Iskole (ඉස්කෝලේ)",
        "channel_key": "derana",
        "channel_name": "DERANA",
        "channel_id": "UCRDDfbYPHX_GUJ4lcQYTc8A",
        "title_keywords": ["Iskole", "ඉස්කෝලේ"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "sangeethe",
        "drama_name": "Sangeethe (සංගීතේ)",
        "channel_key": "derana",
        "channel_name": "DERANA",
        "channel_id": "UCRDDfbYPHX_GUJ4lcQYTc8A",
        "title_keywords": ["Sangeethe", "සංගීතේ"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "deweni_inima",
        "drama_name": "Deweni Inima (දෙවෙනි ඉනිම)",
        "channel_key": "derana",
        "channel_name": "DERANA",
        "channel_id": "UCRDDfbYPHX_GUJ4lcQYTc8A",
        "title_keywords": ["Deweni Inima", "දෙවෙනි ඉනිම"],
        "schedule_type": "WD",
    },

    {
        "drama_key": "man_adarei",
        "drama_name": "Man Adarei (මං ආදරෙයි)",
        "channel_key": "derana",
        "channel_name": "DERANA",
        "channel_id": "UCRDDfbYPHX_GUJ4lcQYTc8A",
        "title_keywords": ["Man Adarei", "මං ආදරෙයි"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "kolamba_kattiya",
        "drama_name": "Kolamba Kattiya (කොළඹ කට්ටිය)",
        "channel_key": "derana",
        "channel_name": "DERANA",
        "channel_id": "UCRDDfbYPHX_GUJ4lcQYTc8A",
        "title_keywords": ["Kolamba Kattiya", "කොළඹ කට්ටිය"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "husmak_lagin",
        "drama_name": "Husmak Lagin (හුස්මක් ලඟින්)",
        "channel_key": "derana",
        "channel_name": "DERANA",
        "channel_id": "UCRDDfbYPHX_GUJ4lcQYTc8A",
        "title_keywords": ["Husmak Lagin", "හුස්මක් ලඟින්"],
        "schedule_type": "WE",
    },

    # ================= SIRASA TV =================
    {
        "drama_key": "aaley",
        "drama_name": "Aaley (ආලේ)",
        "channel_key": "sirasa",
        "channel_name": "SIRASA TV",
        "channel_id": "UCn0XmAUFv6d2tofMFEesSNw",
        "title_keywords": ["Aaley", "ආලේ"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "maayavi",
        "drama_name": "Maayavi (මායාවී)",
        "channel_key": "sirasa",
        "channel_name": "SIRASA TV",
        "channel_id": "UCn0XmAUFv6d2tofMFEesSNw",
        "title_keywords": ["Maayavi", "මායාවී"],
        "schedule_type": "WD",
    },

    {
        "drama_key": "kotu",
        "drama_name": "Kotu (කොටු)",
        "channel_key": "sirasa",
        "channel_name": "SIRASA TV",
        "channel_id": "UCn0XmAUFv6d2tofMFEesSNw",
        "title_keywords": ["Kotu", "කොටු"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "ahankara_adare",
        "drama_name": "Ahankara Adare (අහංකාර ආදරේ)",
        "channel_key": "sirasa",
        "channel_name": "SIRASA TV",
        "channel_id": "UCn0XmAUFv6d2tofMFEesSNw",
        "title_keywords": ["Ahankara Adare", "අහංකාර ආදරේ"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "prema_dadayama",
        "drama_name": "Prema Dadayama (ප්රේම දඩයම)",
        "channel_key": "sirasa",
        "channel_name": "SIRASA TV",
        "channel_id": "UCn0XmAUFv6d2tofMFEesSNw",
        "title_keywords": ["Prema Dadayama", "ප්රේම දඩයම"],
        "schedule_type": "WD",
    },

    # ================= SWARNAVAHINI =================
    {
        "drama_key": "sinto",
        "drama_name": "Sinto (සින්ටෝ)",
        "channel_key": "swarnavahini",
        "channel_name": "SWARNAVAHINI",
        "channel_id": "UCaIc6SgS90ud_RgMSC6hW_w",
        "title_keywords": ["Sinto", "සින්ටෝ"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "hiripoda_wessa",
        "drama_name": "Hiripoda Wessa (හිරිපොද වැස්ස)",
        "channel_key": "swarnavahini",
        "channel_name": "SWARNAVAHINI",
        "channel_id": "UCaIc6SgS90ud_RgMSC6hW_w",
        "title_keywords": ["Hiripoda Wessa", "හිරිපොද වැස්ස"],
        "schedule_type": "WD",
    },

    {
        "drama_key": "pirimi_lamai",
        "drama_name": "Pirimi Lamai (පිරිමි ළමයි)",
        "channel_key": "swarnavahini",
        "channel_name": "SWARNAVAHINI",
        "channel_id": "UCaIc6SgS90ud_RgMSC6hW_w",
        "title_keywords": ["Pirimi Lamai", "පිරිමි ළමයි"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "jahuta",
        "drama_name": "Jahuta (ජහුටා)",
        "channel_key": "swarnavahini",
        "channel_name": "SWARNAVAHINI",
        "channel_id": "UCaIc6SgS90ud_RgMSC6hW_w",
        "title_keywords": ["Jahuta", "ජහුටා"],
        "schedule_type": "WD",
    },

    {
        "drama_key": "ahasin_eha",
        "drama_name": "Ahasin Eha (අහසින් එහා)",
        "channel_key": "swarnavahini",
        "channel_name": "SWARNAVAHINI",
        "channel_id": "UCaIc6SgS90ud_RgMSC6hW_w",
        "title_keywords": ["Ahasin Eha", "අහසින් එහා"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "natath_ayek_sura_mathin",
        "drama_name": "Natath Ayek Sura Mathin (නටත් අයෙක් සුරා මතින්)",
        "channel_key": "swarnavahini",
        "channel_name": "SWARNAVAHINI",
        "channel_id": "UCaIc6SgS90ud_RgMSC6hW_w",
        "title_keywords": ["Natath Ayek Sura Mathin", "නටත් අයෙක් සුරා මතින්"],
        "schedule_type": "WE",
    },
    {
        "drama_key": "jaffnadaraya",
        "drama_name": "Jaffnadaraya (ජැෆ්නාදරය)",
        "channel_key": "swarnavahini",
        "channel_name": "SWARNAVAHINI",
        "channel_id": "UCaIc6SgS90ud_RgMSC6hW_w",
        "title_keywords": ["Jaffnadaraya", "ජැෆ්නාදරය"],
        "schedule_type": "WE",
    },

    # ================= ITN =================
    {
        "drama_key": "pahe_lamai",
        "drama_name": "Pahe Lamai (පහේ ළමයි)",
        "channel_key": "itn",
        "channel_name": "ITN",
        "channel_id": "UCQTcNhAZidy1i9wwmdgf2Lw",
        "title_keywords": ["Pahe Lamai", "පහේ ළමයි"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "sihina_warsha",
        "drama_name": "Sihina Warsha (සිහින වර්ෂා)",
        "channel_key": "itn",
        "channel_name": "ITN",
        "channel_id": "UCQTcNhAZidy1i9wwmdgf2Lw",
        "title_keywords": ["Sihina Warsha", "සිහින වර්ෂා"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "sihineka_thaniwela",
        "drama_name": "Sihineka Thaniwela (සිහිනෙක තනිවෙලා)",
        "channel_key": "itn",
        "channel_name": "ITN",
        "channel_id": "UCQTcNhAZidy1i9wwmdgf2Lw",
        "title_keywords": ["Sihineka Thaniwela", "සිහිනෙක තනිවෙලා"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "visekari",
        "drama_name": "Visekari (විසේකාරී)",
        "channel_key": "itn",
        "channel_name": "ITN",
        "channel_id": "UCQTcNhAZidy1i9wwmdgf2Lw",
        "title_keywords": ["Visekari", "විසේකාරී"],
        "schedule_type": "WD",
    },
    {
        "drama_key": "mage_iperani_pemwathi",
        "drama_name": "Mage Iperani Pemwathi",
        "channel_key": "itn",
        "channel_name": "ITN",
        "channel_id": "UCQTcNhAZidy1i9wwmdgf2Lw",
        "title_keywords": ["Mage Iperani Pemwathi", "මගේ ඉපැරණි පෙම්වතී"],
        "schedule_type": "WE",
    },
    {
        "drama_key": "patti_gedara",
        "drama_name": "Patti Gedara (පට්ටි ගෙදර)",
        "channel_key": "itn",
        "channel_name": "ITN",
        "channel_id": "UCQTcNhAZidy1i9wwmdgf2Lw",
        "title_keywords": ["Patti Gedara", "පට්ටි ගෙදර"],
        "schedule_type": "WE",
    },

    # ================= RUPAVAHINI =================
    {
        "drama_key": "gettuwa",
        "drama_name": "Gettuwa (ගේට්ටුවා)",
        "channel_key": "rupavahini",
        "channel_name": "RUPAVAHINI",
        "channel_id": "UCT83ymyAGm7Gnk_4ifxjxIA",
        "title_keywords": ["Gettuwa", "ගේට්ටුවා"],
        "schedule_type": "WD",
    },

    {
        "drama_key": "dorakada_dewola",
        "drama_name": "Dorakada Dewola (දොරකඩ දෙවොල)",
        "channel_key": "rupavahini",
        "channel_name": "RUPAVAHINI",
        "channel_id": "UCT83ymyAGm7Gnk_4ifxjxIA",
        "title_keywords": ["Dorakada Dewola", "දොරකඩ දෙවොල"],
        "schedule_type": "WE",
    },
]

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY", "")
DATABASE_URL = os.getenv("DATABASE_URL", "")

SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER = os.getenv("SMTP_USER", "")
SMTP_PASS = os.getenv("SMTP_PASS", "")
REPORT_TO = os.getenv("REPORT_TO", "")
TZ = os.getenv("TZ", "Asia/Colombo")