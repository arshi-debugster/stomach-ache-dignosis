print("hello dear user, welcome to arshi's dignostics (^O^)\nPlease fill up the following details <3 ")
name=input("Your name :")
G=input("Your gender(Male/Female):")
a=input("This little program is meant to help you with your big stomach aches. So, are you having a stomach ache right now?\nYes or no?\nenter your answer here:")
if a=="yes":
    print("Alright, so i am going to ask you some questions which will help me identify the root cause of this pain and prescribe you\nmedicines accordingly.\nI request you to answer the following questions honestly so i can help you in a much better way that fixes yor problem.")
    if G=='female' or G=="Female":
        p=input("1.are you currently on your periods?\nyes or no:")
        if p=="yes"or p=="Yes"or p=="YES":
            print("If you are on your periods, your stomach pain may be due to menstrual cramps caused by contractions of the uterus. This is common and can range from mild to severe pain. You can try using a hot water bag or heating pad, rest properly, drink warm fluids, and take pain relief medicines such as Meftal-Spas or Dolo 650 if needed. However, if the pain is very severe or happens frequently, it is best to consult a gynecologist.")
        else:
            b=input("2.are you having some pain in your upper abdomen? \n Or are a feeling a sort of pressure or tightness in your chest?\n (if you feel any of the above plz answer) yer or no:" )
            if b=="yes"or b=="Yes" :
                print("you are probably experiencing acidity, your stomach pain may be caused by excess acid production in the stomach, which can lead to burning, discomfort, bloating, or indigestion. You can try drinking cold milk, avoiding spicy or oily food, eating light meals, and staying hydrated. Medicines such as Gelusil or ENO may help provide relief. However, if the acidity happens very frequently or becomes severe, it is best to consult a doctor.")
            else:
                z=input("3.did you previously had any food which contained the ingrediants which you are allergic to?\nyes or no:")
                if z=="yes" or z=="Yes" or z=="YES":
                    print("If your stomach pain started after eating a particular food, it may be due to a food allergy or food intolerance. This can cause symptoms like stomach cramps, bloating, nausea, diarrhea, or vomiting. You should avoid eating that food again, drink plenty of water, and eat light food until you feel better. Medicines such as Cetirizine may help in mild allergic reactions. However, if you experience severe pain, breathing difficulty, swelling, repeated vomiting, or the symptoms become serious, seek medical help immediately.")
                else:
                    y=input("4.did you recently overate?\nyes or no:")
                    if y=="yes"or y=="Yes" or y=="YES":
                        print("If your stomach pain started after overeating, it may be caused by indigestion or excess pressure on the stomach due to eating too much food at once. This can lead to bloating, heaviness, gas, or discomfort in the abdomen. You should rest for some time, drink warm water, avoid lying down immediately after eating, and eat light food for the next few hours. Medicines such as ENO or Digene may help provide relief. However, if the pain becomes severe or does not improve, it is best to consult a doctor.")
                    else:
                        x=input("5.are facing some bowel movement issues recently, like having liquid faces(diarreah) or constipation type?\nyes or no:")
                        if x=="yes"or x=="Yes" or x=="YES":
                            print("If your stomach pain is accompanied by diarrhea or constipation, it may be caused by a digestive issue or an unhealthy diet. Diarrhea can lead to cramps, loose motions, and dehydration, while constipation may cause bloating, hard stools, and discomfort in the abdomen. You should drink plenty of water, eat light and fiber-rich food, and avoid oily or junk food. Medicines such as ORS for diarrhea or Cremaffin for constipation may help provide relief. However, if the pain becomes severe, lasts for a long time, or you notice fever or blood in stool, consult a doctor immediately.")
                        else:
                            w=input("6. did you recently had any food which was expired or stale?\nyes or no:")
                            if w=="yes"or w=="Yes" or w=="YES":
                                print("If your stomach pain started after eating stale or expired food, it may be due to food poisoning or a stomach infection caused by contaminated food. This can lead to symptoms such as cramps, nausea, vomiting, diarrhea, or fever. You should drink plenty of water, stay hydrated, rest properly, and eat light food until you feel better. Medicines such as ORS or Electral may help prevent dehydration. However, if the symptoms become severe, last for a long time, or include high fever or continuous vomiting, consult a doctor immediately")
                            else:
                                u=input("7. are you feeling bloated, nauseous, acidity like altogether?\nyes or no:")
                                if u=="yes"or u=="Yes" or u=="YES":
                                   print("your stomach pain is caused by indigestion, it may happen due to eating too fast, overeating, oily or spicy food, or difficulty in digesting food properly. This can cause bloating, gas, heaviness, nausea, or a burning sensation in the stomach. You should rest, drink warm water, avoid heavy meals, and eat light food for some time. Medicines such as Digene or Gelusil may help provide relief. However, if the problem happens frequently or the pain becomes severe, it is best to consult a doctor.")
                                else:
                                   print("Sorry dear user but your symptoms do not clearly match any specific condition, so the exact cause of your stomach pain could not be identified. It is recommended to consult a doctor for proper diagnosis and treatment, especially if the pain is severe, frequent, or accompanied by other symptoms.")  
    else:
        b=input("1.are you having some pain in your upper abdomen? \n Or are a feeling a sort of pressure or tightness in your chest?\n (if you feel any of the above plz answer) yer or no:" )
        if b=="yes"or b=="Yes" :
            print("you are probably experiencing acidity, your stomach pain may be caused by excess acid production in the stomach, which can lead to burning, discomfort, bloating, or indigestion. You can try drinking cold milk, avoiding spicy or oily food, eating light meals, and staying hydrated. Medicines such as Gelusil or ENO may help provide relief. However, if the acidity happens very frequently or becomes severe, it is best to consult a doctor.")
        else:
            z=input("2.did you previously had any food which contained the ingrediants which you are allergic to?\nyes or no:")
            if z=="yes" or z=="Yes" or z=="YES":
                print("If your stomach pain started after eating a particular food, it may be due to a food allergy or food intolerance. This can cause symptoms like stomach cramps, bloating, nausea, diarrhea, or vomiting. You should avoid eating that food again, drink plenty of water, and eat light food until you feel better. Medicines such as Cetirizine may help in mild allergic reactions. However, if you experience severe pain, breathing difficulty, swelling, repeated vomiting, or the symptoms become serious, seek medical help immediately.")
            else:
                y=input("3.did you recently overate?\nyes or no:")
                if y=="yes"or y=="Yes" or y=="YES":
                    print("If your stomach pain started after overeating, it may be caused by indigestion or excess pressure on the stomach due to eating too much food at once. This can lead to bloating, heaviness, gas, or discomfort in the abdomen. You should rest for some time, drink warm water, avoid lying down immediately after eating, and eat light food for the next few hours. Medicines such as ENO or Digene may help provide relief. However, if the pain becomes severe or does not improve, it is best to consult a doctor.")
                else:
                    x=input("4. are facing some bowel movement issues recently, like having liquid faces(diarreah) or constipation type?\nyes or no:")
                    if x=="yes"or x=="Yes" or x=="YES":
                        print("If your stomach pain is accompanied by diarrhea or constipation, it may be caused by a digestive issue or an unhealthy diet. Diarrhea can lead to cramps, loose motions, and dehydration, while constipation may cause bloating, hard stools, and discomfort in the abdomen. You should drink plenty of water, eat light and fiber-rich food, and avoid oily or junk food. Medicines such as ORS for diarrhea or Cremaffin for constipation may help provide relief. However, if the pain becomes severe, lasts for a long time, or you notice fever or blood in stool, consult a doctor immediately.")
                    else:
                        w=input("5. did you recently had any food which was expired or stale?\nyes or no:")
                        if w=="yes"or w=="Yes" or w=="YES":
                            print("If your stomach pain started after eating stale or expired food, it may be due to food poisoning or a stomach infection caused by contaminated food. This can lead to symptoms such as cramps, nausea, vomiting, diarrhea, or fever. You should drink plenty of water, stay hydrated, rest properly, and eat light food until you feel better. Medicines such as ORS or Electral may help prevent dehydration. However, if the symptoms become severe, last for a long time, or include high fever or continuous vomiting, consult a doctor immediately")
                        else:
                            u=input("6. are you feeling bloated, nauseous, acidity like altogether?\nyes or no:")
                            if u=="yes"or u=="Yes" or u=="YES":
                               print("your stomach pain is caused by indigestion, it may happen due to eating too fast, overeating, oily or spicy food, or difficulty in digesting food properly. This can cause bloating, gas, heaviness, nausea, or a burning sensation in the stomach. You should rest, drink warm water, avoid heavy meals, and eat light food for some time. Medicines such as Digene or Gelusil may help provide relief. However, if the problem happens frequently or the pain becomes severe, it is best to consult a doctor.")
                            else:
                               print("your symptoms do not clearly match any specific condition, then the exact cause of your stomach pain could not be identified. It is recommended to consult a doctor for proper diagnosis and treatment, especially if the pain is severe, frequent, or accompanied by other symptoms.")  
else:
    print("very well",name,",your stomach seems healthy.")
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    