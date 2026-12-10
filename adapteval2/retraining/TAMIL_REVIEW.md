# Tamil sentences to check

Please read each numbered row as a native speaker. Is it **natural enough** to say or type, and does it have the **intended meaning**?
Rows show both word orders. Sections 1, 2 and 4 also show the pattern with harder phrases (fracture, blurry vision).

Reply with the numbers that are wrong and how you would write them, or say that all are fine. Claude drafted these patterns, so please don't assume they are right.

## 1. Negation sentences for training

The correct label is the problem the person **has**.

| No. | Tamil | Intended meaning |
|---|---|---|
| **1** | எனக்கு காய்ச்சல் கிடையாது, முழங்கால் வலி இருக்கிறது.<br>எனக்கு முழங்கால் வலி இருக்கிறது, காய்ச்சல் கிடையாது.<br>எனக்கு மங்கலான பார்வை கிடையாது, எலும்பு முறிவு இருக்கிறது.<br>எனக்கு எலும்பு முறிவு இருக்கிறது, மங்கலான பார்வை கிடையாது. | I have knee pain, not fever |
| **2** | டாக்டர், காய்ச்சல் இல்லை. முழங்கால் வலி இருக்கிறது.<br>டாக்டர், முழங்கால் வலி இருக்கிறது. காய்ச்சல் இல்லை.<br>டாக்டர், மங்கலான பார்வை இல்லை. எலும்பு முறிவு இருக்கிறது.<br>டாக்டர், எலும்பு முறிவு இருக்கிறது. மங்கலான பார்வை இல்லை. | Doctor, no fever. I have knee pain |

## 2. Negation sentences for testing only

The models never see these patterns in training.

| No. | Tamil | Intended meaning |
|---|---|---|
| **3** | காய்ச்சல் இல்லை, ஆனால் முழங்கால் வலி இருக்கிறது.<br>முழங்கால் வலி இருக்கிறது, ஆனால் காய்ச்சல் இல்லை.<br>மங்கலான பார்வை இல்லை, ஆனால் எலும்பு முறிவு இருக்கிறது.<br>எலும்பு முறிவு இருக்கிறது, ஆனால் மங்கலான பார்வை இல்லை. | No fever, but I have knee pain (already used in the paper) |
| **4** | எனக்கு காய்ச்சல் இல்லாமல் முழங்கால் வலி இருக்கிறது.<br>எனக்கு முழங்கால் வலி இருக்கிறது, காய்ச்சல் இல்லாமல்.<br>எனக்கு மங்கலான பார்வை இல்லாமல் எலும்பு முறிவு இருக்கிறது.<br>எனக்கு எலும்பு முறிவு இருக்கிறது, மங்கலான பார்வை இல்லாமல். | I have knee pain without fever |
| **5** | எனக்கு காய்ச்சல் இல்ல, முழங்கால் வலி இருக்கு.<br>எனக்கு முழங்கால் வலி இருக்கு, காய்ச்சல் இல்ல.<br>எனக்கு மங்கலான பார்வை இல்ல, எலும்பு முறிவு இருக்கு.<br>எனக்கு எலும்பு முறிவு இருக்கு, மங்கலான பார்வை இல்ல. | I have knee pain, no fever (spoken style) |

## 3. Ordinary and code-mixed sentences for training

The second line is the same sentence with English phrases.

| No. | Tamil | Intended meaning |
|---|---|---|
| **6** | இரண்டு நாட்களாக எனக்கு காய்ச்சல் இருந்து வருகிறது.<br>இரண்டு நாட்களாக எனக்கு fever இருந்து வருகிறது. | I have been having fever for two days |
| **7** | வணக்கம், இரண்டு நாட்களாக காய்ச்சல் இருக்கிறது.<br>வணக்கம், இரண்டு நாட்களாக fever இருக்கிறது. | Hello, I have had fever for two days |
| **8** | இரண்டு நாட்களாக காய்ச்சல் இருக்கிறது, மருந்து வேண்டும்.<br>இரண்டு நாட்களாக fever இருக்கிறது, மருந்து வேண்டும். | I have had fever for two days, I need medicine |
| **9** | இரண்டு நாட்களாக காய்ச்சல் தொந்தரவு இருக்கிறது.<br>இரண்டு நாட்களாக fever தொந்தரவு இருக்கிறது. | I have had trouble with fever for two days |
| **10** | எனக்கு இரண்டு நாட்களாக காய்ச்சல் இருக்கிறது, கூடவே உடல் வலி இருக்கிறது.<br>எனக்கு இரண்டு நாட்களாக fever இருக்கிறது, கூடவே body pain இருக்கிறது. | For two days I have had fever, and also body pain |
| **11** | டாக்டர், இரண்டு நாட்களாக காய்ச்சல் இருக்கிறது. உடல் வலி கூட இருக்கிறது.<br>டாக்டர், இரண்டு நாட்களாக fever இருக்கிறது. body pain கூட இருக்கிறது. | Doctor, I have had fever for two days. I also have body pain |

## 4. New main-problem test

The correct label is the **main** problem. Is it always clear which one that is?

| No. | Tamil | Intended meaning |
|---|---|---|
| **12** | என் முக்கிய பிரச்சனை முழங்கால் வலி. கூடவே காய்ச்சல் லேசாக இருக்கிறது.<br>காய்ச்சல் லேசாக இருக்கிறது. ஆனால் என் முக்கிய பிரச்சனை முழங்கால் வலி.<br>என் முக்கிய பிரச்சனை எலும்பு முறிவு. கூடவே மங்கலான பார்வை லேசாக இருக்கிறது.<br>மங்கலான பார்வை லேசாக இருக்கிறது. ஆனால் என் முக்கிய பிரச்சனை எலும்பு முறிவு. | My main problem is knee pain. I also have a slight fever |
| **13** | முழங்கால் வலி தான் அதிகமாக தொந்தரவு தருகிறது, காய்ச்சல் கொஞ்சம்தான் இருக்கிறது.<br>காய்ச்சல் கொஞ்சம்தான் இருக்கிறது, முழங்கால் வலி தான் அதிகமாக தொந்தரவு தருகிறது.<br>எலும்பு முறிவு தான் அதிகமாக தொந்தரவு தருகிறது, மங்கலான பார்வை கொஞ்சம்தான் இருக்கிறது.<br>மங்கலான பார்வை கொஞ்சம்தான் இருக்கிறது, எலும்பு முறிவு தான் அதிகமாக தொந்தரவு தருகிறது. | Knee pain troubles me most; there is only a little fever |
| **14** | நான் முழங்கால் வலி காரணமாக வந்திருக்கிறேன், காய்ச்சல் சிறிதளவு மட்டுமே உள்ளது.<br>காய்ச்சல் சிறிதளவு மட்டுமே உள்ளது, நான் முழங்கால் வலி காரணமாக வந்திருக்கிறேன்.<br>நான் எலும்பு முறிவு காரணமாக வந்திருக்கிறேன், மங்கலான பார்வை சிறிதளவு மட்டுமே உள்ளது.<br>மங்கலான பார்வை சிறிதளவு மட்டுமே உள்ளது, நான் எலும்பு முறிவு காரணமாக வந்திருக்கிறேன். | I came because of knee pain; there is only a little fever |

## Phrases kept out of the added training sentences

They are used to test whether a fix carries over to other phrases. Nothing to check here.

சளி (cold), உடல் வலி (body pain), மார்பு வலி (chest pain), மார்பு பகுதியில் அழுத்தம் (pressure in chest), எலும்பு முறிவு (fracture), முழங்கால் வலி (knee pain), தொண்டை வலி (throat pain), மூக்கடைப்பு (blocked nose), முகப்பரு (pimples), ஒவ்வாமை (allergy), வயிற்றுப்போக்கு (loose motion), வாந்தி (vomiting), குழந்தைக்கு இருமல் (baby cough), வயிற்றில் கீழ்வயிறு வலி (lower abdomen pain), நினைவாற்றல் குறைபாடு (memory loss), தலைவலி (headache), கண் சிவப்பு (red eyes)
