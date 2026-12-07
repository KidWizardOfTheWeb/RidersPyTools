CHR_SONIC = 0
CHR_TAILS = 1
CHR_KNUCKLES = 2
CHR_AMY = 3
CHR_JET = 4
CHR_STORM = 5
CHR_WAVE = 6
CHR_EGGMAN = 7
CHR_CREAM = 8
CHR_ROUGE = 9
CHR_SHADOW = 10
CHR_SUPER_SONIC = 11
CHR_NIGHTS = 12
CHR_AIAI = 13
CHR_ULALA = 14
CHR_E10G = 15
CHR_E10R = 16

# TE Characters start here
CHR_SILVER = 17
CHR_METAL_SONIC = 18
CHR_EMERL = 19
CHR_BLAZE = 20
CHR_CHAOS = 21
CHR_TIKAL = 22
CHR_MIKU = 23
CHR_COSMO = 24
CHR_ESPIO = 25
CHR_CHARMY = 26
CHR_VECTOR = 27
CHR_SURGE = 28
CHR_RISTAR = 29
CHR_ZAZZ = 30
CHR_GEMERL = 31
CHR_HONEY = 32
CHR_VARIABLE = 33

CHR_ID_TO_NAME = {
    CHR_SONIC: "Sonic",
    CHR_TAILS: "Tails",
    CHR_KNUCKLES: "Knuckles",
    CHR_AMY: "Amy",
    CHR_JET: "Jet",
    CHR_STORM: "Storm",
    CHR_WAVE: "Wave",
    CHR_EGGMAN: "Dr. Eggman",
    CHR_CREAM: "Cream",
    CHR_ROUGE: "Rouge",
    CHR_SHADOW: "Shadow",
    CHR_SUPER_SONIC: "Super Sonic",
    CHR_NIGHTS: "NiGHTS",
    CHR_AIAI: "AiAi",
    CHR_ULALA: "Ulala",
    CHR_E10G: "E-10000G",
    CHR_E10R: "E-10000R"
}
ALL_CHRS = list(CHR_ID_TO_NAME.keys())

TE_CHR_ID_TO_NAME = {
    CHR_SILVER: "Silver",
    CHR_METAL_SONIC: "Metal Sonic",
    CHR_EMERL: "Emerl",
    CHR_BLAZE: "Blaze",
    CHR_CHAOS: "Chaos",
    CHR_TIKAL: "Tikal",
    CHR_MIKU: "Miku",
    CHR_COSMO: "Cosmo",
    CHR_ESPIO: "Espio",
    CHR_CHARMY: "Charmy",
    CHR_VECTOR: "Vector",
    CHR_SURGE: "Surge",
    CHR_RISTAR: "Ristar",
    CHR_ZAZZ: "Zazz",
    CHR_GEMERL: "Gemerl",
    CHR_HONEY: "Honey",
    CHR_VARIABLE: "Variable"
}
TE_CHRS = list(TE_CHR_ID_TO_NAME.keys())

ALL_TE_CHRS = ALL_CHRS + TE_CHRS

ALL_TE_CHR_ID_TO_NAME = CHR_ID_TO_NAME | TE_CHR_ID_TO_NAME

CHR_ID_TO_DEFAULT_GEAR_NAME = {
    CHR_SONIC: "Blue Star",
    CHR_TAILS: "Yellow Tail",
    CHR_KNUCKLES: "Red Rock",
    CHR_AMY: "Pink Rose",
    CHR_JET: "Type-J",
    CHR_STORM: "Type-S",
    CHR_WAVE: "Type-W",
    CHR_CREAM: "Smile",
    CHR_ROUGE: "Temptation",
    CHR_NIGHTS: "Night Sky",
    CHR_AIAI: "BANANA",
    CHR_ULALA: "Channel-5",
    CHR_E10G: "E-gearG",
    CHR_E10R: "E-gearR"
}

TE_CHR_ID_TO_DEFAULT_GEAR_NAME = {
    CHR_SILVER: "Psychic Wave",
    CHR_METAL_SONIC: "Stardust Speeder",
    CHR_EMERL: "Gizoid Gear",
    CHR_BLAZE: "Burning Scepter",
    CHR_CHAOS: "Hydrokinesis",
    CHR_TIKAL: "Mystic Melody",
    CHR_MIKU: "Weekender",
    CHR_COSMO: "Blossom",
    CHR_ESPIO: "Shinobi Way",
    CHR_CHARMY: "Hive Mind",
    CHR_VECTOR: "Croc 'n Roll",
    CHR_SURGE: "Rebellion",
    CHR_RISTAR: "Shooting Star",
    CHR_ZAZZ: "Moon Mech",
    CHR_GEMERL: "Guardian",
    CHR_HONEY: "Fighting Viper",
    CHR_VARIABLE: "Default Gear"
}

ALL_TE_CHR_ID_TO_DEFAULT_GEAR_NAME = CHR_ID_TO_DEFAULT_GEAR_NAME | TE_CHR_ID_TO_DEFAULT_GEAR_NAME