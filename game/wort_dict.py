
import random

wort_dict = {
    "Züridütsch": {
        "Aarbet": ("Arbeit", "f"),
        "Adrässe": ("Adresse", "f"),
        "Besserig": ("Besserung", "f"),
        "Brüeder": ("Bruder", "m"),
        "Bueb": ("Knabe", "m"),
        "Chind": ("Kind", "n"),
        "Chindsgi": ("Kindergarten", "m"),
        "Fuess": ("Fuss", "m"),
        "Lüüt": ("Leute", "pl"),
        "Mäitli": ("Mädchen", "n")
    },
    "Nicht-Züridütsch": {
        "Klumser": "falsch",
        "Torfel": "falsch",
        "Wohnung": "falsch",
        "Worpel": "falsch",
        "Zräcken": "falsch",
        "Mürkel": "falsch",
        "Farrad": "falsch",
        "Warfel": "falsch",
        "Krauben": "falsch",
        "Blost": "falsch",
        "Schläbenwerk": "falsch",
        "Grüünzfalter": "falsch",
        "Klumserrad": "falsch",
        "Blosthügel": "falsch",
        "Wörpelstein": "falsch",
        "Torfbalken": "falsch",
        "Brälfenhaus": "falsch",
        "Zreckung": "falsch"
    }
}

def get_random_word():
    # Wählen Sie zufällig aus den Züridütsch und Nicht-Züridütsch
    category = random.choice(list(wort_dict.keys()))
    
    if category == "Züridütsch":
        word, _ = random.choice(list(wort_dict[category].items()))
        return word, True
    else:
        word = random.choice(list(wort_dict[category].keys()))
        return word, False
