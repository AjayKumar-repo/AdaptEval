# -*- coding: utf-8 -*-
"""
Lexicons for synthetic Tamil medical complaint -> department routing dataset.

Each department maps to a list of symptom entries. Each entry is a dict with:
  - "ta": canonical Tamil phrase
  - "tanglish": common Tanglish (Latin-script / English-mixed) variant
  - "ta_alt": an alternate Tamil phrasing/synonym (for synonym-robustness tests later)

NOTE: These are intentionally simple, common patient-facing phrasings rather than
clinical terminology, since the model needs to route everyday patient complaints.
"""

DEPARTMENTS = [
    "General Medicine",
    "Cardiology",
    "Orthopedics",
    "ENT",
    "Dermatology",
    "Gastroenterology",
    "Pediatrics",
    "Gynecology",
    "Neurology",
    "Ophthalmology",
]

SYMPTOMS = {
    "General Medicine": [
        {"ta": "காய்ச்சல்", "tanglish": "fever", "ta_alt": "ஜுரம்"},
        {"ta": "சளி", "tanglish": "cold", "ta_alt": "சளி பிடிப்பு"},
        {"ta": "உடல் வலி", "tanglish": "body pain", "ta_alt": "மேனி வலி"},
        {"ta": "சோர்வு", "tanglish": "weakness", "ta_alt": "களைப்பு"},
        {"ta": "குளிர் காய்ச்சல்", "tanglish": "chills and fever", "ta_alt": "நடுக்கத்துடன் காய்ச்சல்"},
        {"ta": "தும்மல்", "tanglish": "sneezing", "ta_alt": "தொடர் தும்மல்"},
    ],
    "Cardiology": [
        {"ta": "மார்பு வலி", "tanglish": "chest pain", "ta_alt": "நெஞ்சு வலி"},
        {"ta": "இதயத் துடிப்பு அதிகரிப்பு", "tanglish": "heart palpitations", "ta_alt": "மார்பு படபடப்பு"},
        {"ta": "மூச்சுத் திணறல்", "tanglish": "breathlessness", "ta_alt": "மூச்சு வாங்குதல்"},
        {"ta": "உயர் இரத்த அழுத்தம்", "tanglish": "high BP", "ta_alt": "ரத்த அழுத்தம் அதிகரிப்பு"},
        {"ta": "மார்பு பகுதியில் அழுத்தம்", "tanglish": "pressure in chest", "ta_alt": "நெஞ்சில் கனம்"},
    ],
    "Orthopedics": [
        {"ta": "மூட்டு வலி", "tanglish": "joint pain", "ta_alt": "சந்து வலி"},
        {"ta": "முதுகு வலி", "tanglish": "back pain", "ta_alt": "முதுகெலும்பு வலி"},
        {"ta": "எலும்பு முறிவு", "tanglish": "fracture", "ta_alt": "எலும்பு உடைவு"},
        {"ta": "முழங்கால் வலி", "tanglish": "knee pain", "ta_alt": "மண்டி வலி"},
        {"ta": "தோள்பட்டை வலி", "tanglish": "shoulder pain", "ta_alt": "தோள் வலி"},
    ],
    "ENT": [
        {"ta": "காது வலி", "tanglish": "ear pain", "ta_alt": "காதில் வலி"},
        {"ta": "தொண்டை வலி", "tanglish": "throat pain", "ta_alt": "தொண்டையில் கரகரப்பு"},
        {"ta": "காது கேளாமை", "tanglish": "hearing problem", "ta_alt": "செவிட்டுத்தன்மை"},
        {"ta": "மூக்கடைப்பு", "tanglish": "blocked nose", "ta_alt": "மூக்கு அடைப்பு"},
        {"ta": "குரல் கம்மல்", "tanglish": "voice loss", "ta_alt": "குரல் கரகரப்பு"},
    ],
    "Dermatology": [
        {"ta": "தோல் அரிப்பு", "tanglish": "skin rash", "ta_alt": "தோலில் சொறி"},
        {"ta": "அரிப்பு", "tanglish": "itching", "ta_alt": "தினவு"},
        {"ta": "முகப்பரு", "tanglish": "pimples", "ta_alt": "முகத்தில் கட்டிகள்"},
        {"ta": "ஒவ்வாமை", "tanglish": "allergy", "ta_alt": "தோல் ஒவ்வாமை"},
        {"ta": "தோல் வறட்சி", "tanglish": "dry skin", "ta_alt": "தோல் உரிதல்"},
    ],
    "Gastroenterology": [
        {"ta": "வயிற்று வலி", "tanglish": "stomach pain", "ta_alt": "வயிற்றில் வலி"},
        {"ta": "அமிலத்தன்மை", "tanglish": "acidity", "ta_alt": "புளிப்பு ஏப்பம்"},
        {"ta": "வயிற்றுப்போக்கு", "tanglish": "loose motion", "ta_alt": "பேதி"},
        {"ta": "மலச்சிக்கல்", "tanglish": "constipation", "ta_alt": "மலம் கழிக்க சிரமம்"},
        {"ta": "வாந்தி", "tanglish": "vomiting", "ta_alt": "குமட்டல்"},
    ],
    "Pediatrics": [
        {"ta": "குழந்தைக்கு காய்ச்சல்", "tanglish": "baby fever", "ta_alt": "சிசுவுக்கு ஜுரம்"},
        {"ta": "குழந்தைக்கு இருமல்", "tanglish": "baby cough", "ta_alt": "குழந்தைக்கு இருமல் தொந்தரவு"},
        {"ta": "தடுப்பூசி தேவை", "tanglish": "vaccination needed", "ta_alt": "தடுப்பூசி போடணும்"},
        {"ta": "குழந்தை சாப்பிடுவதில்லை", "tanglish": "baby not eating", "ta_alt": "பசியின்மை குழந்தைக்கு"},
        {"ta": "குழந்தைக்கு வயிற்று வலி", "tanglish": "baby stomach pain", "ta_alt": "சிசுவுக்கு வயிறு வலி"},
    ],
    "Gynecology": [
        {"ta": "மாதவிடாய் வலி", "tanglish": "periods pain", "ta_alt": "மாதவிலக்கு வலி"},
        {"ta": "கர்ப்பப் பரிசோதனை", "tanglish": "pregnancy checkup", "ta_alt": "கர்ப்ப காலப் பரிசோதனை"},
        {"ta": "ஒழுங்கற்ற மாதவிடாய்", "tanglish": "irregular periods", "ta_alt": "மாதவிலக்கு தாமதம்"},
        {"ta": "வயிற்றில் கீழ்வயிறு வலி", "tanglish": "lower abdomen pain", "ta_alt": "கீழ்வயிறு இழுப்பு"},
    ],
    "Neurology": [
        {"ta": "தலைவலி", "tanglish": "headache", "ta_alt": "தலையில் வலி"},
        {"ta": "தலைச்சுற்றல்", "tanglish": "giddiness", "ta_alt": "தலை சுற்றுதல்"},
        {"ta": "உணர்வின்மை", "tanglish": "numbness", "ta_alt": "கை கால் மரத்துப்போதல்"},
        {"ta": "வலிப்பு", "tanglish": "fits", "ta_alt": "வலிப்பு தாக்கம்"},
        {"ta": "நினைவாற்றல் குறைபாடு", "tanglish": "memory loss", "ta_alt": "மறதி பிரச்சனை"},
    ],
    "Ophthalmology": [
        {"ta": "கண் வலி", "tanglish": "eye pain", "ta_alt": "கண்ணில் வலி"},
        {"ta": "மங்கலான பார்வை", "tanglish": "blurry vision", "ta_alt": "பார்வை மங்கல்"},
        {"ta": "கண் சிவப்பு", "tanglish": "red eyes", "ta_alt": "கண்களில் சிவத்தல்"},
        {"ta": "கண்ணில் அரிப்பு", "tanglish": "itchy eyes", "ta_alt": "கண் அரிப்பு"},
    ],
}

DURATIONS = [
    "இரண்டு நாட்களாக",
    "ஒரு வாரமாக",
    "நேற்று முதல்",
    "காலை முதல்",
    "மூன்று நாட்களாக",
    "சில மணி நேரமாக",
]

SEVERITIES = [
    "அதிகமாக",
    "லேசாக",
    "தாங்க முடியாமல்",
    "மிதமாக",
]
