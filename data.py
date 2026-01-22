characters = [
    # Boek 1: Gardens of the Moon
    {
        "naam": "Ganoes Paran",
        "type": "Personage",
        "affiliatie": "Bridgeburners",
        "god": None,
        "cult": None,
        "relaties": ["Tattersail", "Whiskeyjack", "Quick Ben"]
    },
    {
        "naam": "Tattersail",
        "type": "Personage",
        "affiliatie": "Bridgeburners",
        "god": None,
        "cult": None,
        "relaties": ["Ganoes Paran", "Quick Ben"]
    },
    {
        "naam": "Whiskeyjack",
        "type": "Personage",
        "affiliatie": "Bridgeburners",
        "god": None,
        "cult": None,
        "relaties": ["Ganoes Paran", "Fiddler"]
    },
    {
        "naam": "Anomander Rake",
        "type": "Personage",
        "affiliatie": "Tiste Andii",
        "god": None,
        "cult": None,
        "relaties": ["Moon's Spawn"]
    },
    {
        "naam": "Moon's Spawn",
        "type": "Vliegend Fort",
        "affiliatie": "Tiste Andii",
        "god": None,
        "cult": None,
        "relaties": ["Anomander Rake"]
    },

    # Boek 2: Deadhouse Gates
    {
        "naam": "Coltaine",
        "type": "Personage",
        "affiliatie": "Malazan Leger",
        "god": None,
        "cult": None,
        "relaties": ["Duiker", "Rhulad Sengar"]
    },
    {
        "naam": "Duiker",
        "type": "Personage",
        "affiliatie": "Historicus",
        "god": None,
        "cult": None,
        "relaties": ["Coltaine"]
    },
    {
        "naam": "Rhulad Sengar",
        "type": "Personage",
        "affiliatie": "Sengar Clan",
        "god": None,
        "cult": None,
        "relaties": ["Coltaine"]
    },

    # Goden
    {
        "naam": "Fener",
        "type": "God",
        "affiliatie": None,
        "cult": "Aanbidders van Fener",
        "vijand": ["Shadow", "Hood"],
        "relaties": ["Hood"]
    },
    {
        "naam": "Hood",
        "type": "God",
        "affiliatie": None,
        "cult": "Hood Cult",
        "vijand": ["Fener"],
        "relaties": []
    },
    {
        "naam": "Shadow",
        "type": "God",
        "affiliatie": None,
        "cult": "Shadow Cult",
        "vijand": ["Fener"],
        "relaties": []
    },

    # Cults / genootschappen
    {
        "naam": "Bridgeburners",
        "type": "Cult",
        "affiliatie": "Malazan Leger",
        "vijand": ["Shadow Cult"],
        "relaties": ["Tattersail", "Whiskeyjack"]
    },
    {
        "naam": "Shadow Cult",
        "type": "Cult",
        "affiliatie": "Assassins",
        "vijand": ["Bridgeburners", "Fener Cult"],
        "relaties": []
    },
    {
        "naam": "Fener Cult",
        "type": "Cult",
        "affiliatie": None,
        "vijand": ["Shadow Cult"],
        "relaties": []
    }
]
