import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS documentos (id INTEGER PRIMARY KEY, texto TEXT, embedding BLOB)")


dados = [
    ("Out of the entire human population, one third of all people on Earth have no access to drinking water. This can not only cause diseases like E.Coli, ebola, Hepatatis A and lead poisoning, but also is the greatest contributor to child deaths, by diarrhea or other waterborne diseases. Even worse, it is estimated that less than 1% of all water on Earth is drinkable and not harmful to the human body, being that the rest are either saltwater, which can’t hydrate a human, polluted by trash and other harmful chemicals thrown in the oceans, or both at once. What we need is a method of treating this water that is simple, cheap and can be spread to nations that don’t already have systems put in place for this exact purpose.", None),
    ("Safewater capsules are medicine-like tablets that can be added to water to purify its contents, in order to sanitize and disinfect the water. Such tabloids are carried by the dozen in small bottles that are more convenient than containers for similar products. The pill itself contains a mixture of sodium bicarbonate, potassium alum and calcium hypochlorate that, one by one, rid water of its impurities.", None),
    ("Of course, this isn’t a new idea. Several universities and corporations have made something similar to what we propose. One example is P&G Water Purifier Packets that since 2019 have been producing a product with the same purpose. However, with the recent rise in shipping fees and taxes all over the world, especially from the US, it’s become innefficient and extremely expensive to buy products like this from foreign nations. ", None),
    ("Pollutants are not the only thing that can cause water to be unsafe to consume. Acidity, or the concentration of hydrogen cations in a fluid substance, can also bring about health risks if not handled properly (i.e ulcers, heartburn, nausea, vomiting, among others. We determine a substance’s acidity by it’s pH (power of Hydrogen). The lower the pH, the more acidic something is, while a higher pH means a more basic substance.", None),
    ("Most water made for human consumption, bottled, filtered or otherwise, sits at a pH of around 7.5, with the USEPA (Unites States Environmental Protection Agency) claiming anything between a pH of 6.5 and 8.5 is completely safe for consumption. However, many nations either don’t have the funds or the willingness to install preventative measures against the overconsumption and commercialization of overly acidic water. Having an alkaline agent inside our capsules makes it so that even rainwater (which sits at pH of 5.0 to 5.5) can be neutralized to within that Goldilocks Zone as well as making sure the other elements function properly.", None),
    ("Potassium alum: also known as KAl(SO₄)₂·12H₂O, potassium alum is the main coagulant of our capsules. It works by rapidly being broken down when introduced to water (a process known as hydrolysis), which creates positively-charged aluminum hydroxide gelatinous precipitates. The positive charge of these “particles” attract and neutralize negatively charged pollutants in the water, like dirt, organic matter, waste and other floating matter, which all come together to form small spheres (also known as flocs) that sink to the bottom of the container due to their density/weight. these flocs can subsequently be filtered and thrown out.", None),
    ("Calcium hypochlorate: Often used for disinfection of pools, this substance can kill most harmful pathogens, such as bacteria, viruses and protozoa.", None),
    ("Sodium Bicarbonate: This is our alkaline agent, which has the goal of elevating the body of water’s pH and ensuring the functioning of the other two substances of the SafeWater capsules.", None),
    ("Besides our effort in providing an accessible product related to water issues, our team made sure to provide a platform that contains an informative section, including crucial data, such as articles and researches, and an interactive section, in which there are activities that shall engage our users, such as quizzes and even an AI with the purpose of offering clear orientation to its users. WABOT, the name of our AI, is created to help everyone clear their doubts and ask their questions to the topic, we are going to use the “phi” AI by Microsoft as a base and we will train the AI to perform with maximum capacity.", None),
]


cursor.executemany("INSERT INTO documentos (texto, embedding) VALUES (?, ?)", dados)
conn.commit()
conn.close()

