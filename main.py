import matplotlib.pyplot as plt
import random

bugs = {
    "protura" : ["Bug/Protura-1.jpeg","Bug/Protura-2.jpeg","Bug/Protura-3.jpeg","Bug/Protura-4.jpeg","Bug/Protura-5.jpeg","Bug/Protura-6.jpeg","Bug/Protura-7.jpeg","Bug/Protura-8.jpeg","Bug/Protura-9.jpeg","Bug/Protura-0.jpeg"],
    "collembola" : ["Bug/Collembola-1.jpeg","Bug/Collembola-2.jpeg","Bug/Collembola-3.jpeg","Bug/Collembola-4.jpeg","Bug/Collembola-5.jpeg","Bug/Collembola-6.jpeg","Bug/Collembola-7.jpeg","Bug/Collembola-8.jpeg","Bug/Collembola-9.jpeg","Bug/Collembola-0.jpeg"],
    "diplura" : ["Bug/Diplura-1.jpeg","Bug/Diplura-2.jpeg","Bug/Diplura-3.jpeg","Bug/Diplura-4.jpeg","Bug/Diplura-5.jpeg","Bug/Diplura-6.jpeg","Bug/Diplura-7.jpeg","Bug/Diplura-8.jpeg","Bug/Diplura-9.jpeg","Bug/Diplura-0.jpeg"],
    "thysanura" : ["Bug/Thysanura-1.jpeg","Bug/Thysanura-2.jpeg","Bug/Thysanura-3.jpeg","Bug/Thysanura-4.jpeg","Bug/Thysanura-5.jpeg","Bug/Thysanura-6.jpeg","Bug/Thysanura-7.jpeg","Bug/Thysanura-8.jpeg","Bug/Thysanura-9.jpeg","Bug/Thysanura-0.jpeg"],
    "ephemeroptera" : ["Bug/Ephemeroptera-1.jpeg","Bug/Ephemeroptera-2.jpeg","Bug/Ephemeroptera-3.jpeg","Bug/Ephemeroptera-4.jpeg","Bug/Ephemeroptera-5.jpeg","Bug/Ephemeroptera-6.jpeg","Bug/Ephemeroptera-7.jpeg","Bug/Ephemeroptera-8.jpeg","Bug/Ephemeroptera-9.jpeg","Bug/Ephemeroptera-0.jpeg"],
    "odonata" : ["Bug/Odonata-1.jpeg","Bug/Odonata-2.jpeg","Bug/Odonata-3.jpeg","Bug/Odonata-4.jpeg","Bug/Odonata-5.jpeg","Bug/Odonata-6.jpeg","Bug/Odonata-7.jpeg","Bug/Odonata-8.jpeg","Bug/Odonata-9.jpeg","Bug/Odonata-0.jpeg"],
    "aeschnidae" : ["Bug/Aeschnidae-1.jpeg","Bug/Aeschnidae-2.jpeg","Bug/Aeschnidae-3.jpeg","Bug/Aeschnidae-4.jpeg","Bug/Aeschnidae-5.jpeg","Bug/Aeschnidae-6.jpeg","Bug/Aeschnidae-7.jpeg","Bug/Aeschnidae-8.jpeg","Bug/Aeschnidae-9.jpeg","Bug/Aeschnidae-0.jpeg"],
    "gomphidae" : ["Bug/Gomphidae-1.jpeg","Bug/Gomphidae-2.jpeg","Bug/Gomphidae-3.jpeg","Bug/Gomphidae-4.jpeg","Bug/Gomphidae-5.jpeg","Bug/Gomphidae-6.jpeg","Bug/Gomphidae-7.jpeg","Bug/Gomphidae-8.jpeg","Bug/Gomphidae-9.jpeg","Bug/Gomphidae-0.jpeg"],
    "libellulidae" : ["Bug/Libellulidae-1.jpeg","Bug/Libellulidae-2.jpeg","Bug/Libellulidae-3.jpeg","Bug/Libellulidae-4.jpeg","Bug/Libellulidae-5.jpeg","Bug/Libellulidae-6.jpeg","Bug/Libellulidae-7.jpeg","Bug/Libellulidae-8.jpeg","Bug/Libellulidae-9.jpeg","Bug/Libellulidae-0.jpeg"],
    "lestidae" : ["Bug/Lestidae-1.jpeg","Bug/Lestidae-2.jpeg","Bug/Lestidae-3.jpeg","Bug/Lestidae-4.jpeg","Bug/Lestidae-5.jpeg","Bug/Lestidae-6.jpeg","Bug/Lestidae-7.jpeg","Bug/Lestidae-8.jpeg","Bug/Lestidae-9.jpeg","Bug/Lestidae-0.jpeg"],
    "coenagrionidae" : ["Bug/Coenagrionidae-1.jpeg","Bug/Coenagrionidae-2.jpeg","Bug/Coenagrionidae-3.jpeg","Bug/Coenagrionidae-4.jpeg","Bug/Coenagrionidae-5.jpeg","Bug/Coenagrionidae-6.jpeg","Bug/Coenagrionidae-7.jpeg","Bug/Coenagrionidae-8.jpeg","Bug/Coenagrionidae-9.jpeg","Bug/Coenagrionidae-0.jpeg"],
    "blattodea" : ["Bug/Blattodea-1.jpeg","Bug/Blattodea-2.jpeg","Bug/Blattodea-3.jpeg","Bug/Blattodea-4.jpeg","Bug/Blattodea-5.jpeg","Bug/Blattodea-6.jpeg","Bug/Blattodea-7.jpeg","Bug/Blattodea-8.jpeg","Bug/Blattodea-9.jpeg","Bug/Blattodea-0.jpeg"],
    "mantodea" : ["Bug/Mantodea-1.jpeg","Bug/Mantodea-2.jpeg","Bug/Mantodea-3.jpeg","Bug/Mantodea-4.jpeg","Bug/Mantodea-5.jpeg","Bug/Mantodea-6.jpeg","Bug/Mantodea-7.jpeg","Bug/Mantodea-8.jpeg","Bug/Mantodea-9.jpeg","Bug/Mantodea-0.jpeg"],
    "isoptera" : ["Bug/Isoptera-1.jpeg","Bug/Isoptera-2.jpeg","Bug/Isoptera-3.jpeg","Bug/Isoptera-4.jpeg","Bug/Isoptera-5.jpeg","Bug/Isoptera-6.jpeg","Bug/Isoptera-7.jpeg","Bug/Isoptera-8.jpeg","Bug/Isoptera-9.jpeg","Bug/Isoptera-0.jpeg"],
    "grylloblattodea" : ["Bug/Grylloblattodea-1.jpeg","Bug/Grylloblattodea-2.jpeg","Bug/Grylloblattodea-3.jpeg","Bug/Grylloblattodea-4.jpeg","Bug/Grylloblattodea-5.jpeg","Bug/Grylloblattodea-6.jpeg","Bug/Grylloblattodea-7.jpeg","Bug/Grylloblattodea-8.jpeg","Bug/Grylloblattodea-9.jpeg","Bug/Grylloblattodea-0.jpeg"],
    "dermaptera" : ["Bug/Dermaptera-1.jpeg","Bug/Dermaptera-2.jpeg","Bug/Dermaptera-3.jpeg","Bug/Dermaptera-4.jpeg","Bug/Dermaptera-5.jpeg","Bug/Dermaptera-6.jpeg","Bug/Dermaptera-7.jpeg","Bug/Dermaptera-8.jpeg","Bug/Dermaptera-9.jpeg","Bug/Dermaptera-0.jpeg"],
    "plecoptera" : ["Bug/Plecoptera-1.jpeg","Bug/Plecoptera-2.jpeg","Bug/Plecoptera-3.jpeg","Bug/Plecoptera-4.jpeg","Bug/Plecoptera-5.jpeg","Bug/Plecoptera-6.jpeg","Bug/Plecoptera-7.jpeg","Bug/Plecoptera-8.jpeg","Bug/Plecoptera-9.jpeg","Bug/Plecoptera-0.jpeg"],
    "orthoptera" : ["Bug/Orthoptera-1.jpeg","Bug/Orthoptera-2.jpeg","Bug/Orthoptera-3.jpeg","Bug/Orthoptera-4.jpeg","Bug/Orthoptera-5.jpeg","Bug/Orthoptera-6.jpeg","Bug/Orthoptera-7.jpeg","Bug/Orthoptera-8.jpeg","Bug/Orthoptera-9.jpeg","Bug/Orthoptera-0.jpeg"],
    "tetrigidae" : ["Bug/Tetrigidae-1.jpeg","Bug/Tetrigidae-2.jpeg","Bug/Tetrigidae-3.jpeg","Bug/Tetrigidae-4.jpeg","Bug/Tetrigidae-5.jpeg","Bug/Tetrigidae-6.jpeg","Bug/Tetrigidae-7.jpeg","Bug/Tetrigidae-8.jpeg","Bug/Tetrigidae-9.jpeg","Bug/Tetrigidae-0.jpeg"],
    "acrididae" : ["Bug/Acrididae-1.jpeg","Bug/Acrididae-2.jpeg","Bug/Acrididae-3.jpeg","Bug/Acrididae-4.jpeg","Bug/Acrididae-5.jpeg","Bug/Acrididae-6.jpeg","Bug/Acrididae-7.jpeg","Bug/Acrididae-8.jpeg","Bug/Acrididae-9.jpeg","Bug/Acrididae-0.jpeg"],
    "tettigoniidae" : ["Bug/Tettigoniidae-1.jpeg","Bug/Tettigoniidae-2.jpeg","Bug/Tettigoniidae-3.jpeg","Bug/Tettigoniidae-4.jpeg","Bug/Tettigoniidae-5.jpeg","Bug/Tettigoniidae-6.jpeg","Bug/Tettigoniidae-7.jpeg","Bug/Tettigoniidae-8.jpeg","Bug/Tettigoniidae-9.jpeg","Bug/Tettigoniidae-0.jpeg"],
    "gryllacrididae" : ["Bug/Gryllacrididae-1.jpeg","Bug/Gryllacrididae-2.jpeg","Bug/Gryllacrididae-3.jpeg","Bug/Gryllacrididae-4.jpeg","Bug/Gryllacrididae-5.jpeg","Bug/Gryllacrididae-6.jpeg","Bug/Gryllacrididae-7.jpeg","Bug/Gryllacrididae-8.jpeg","Bug/Gryllacrididae-9.jpeg","Bug/Gryllacrididae-0.jpeg"],
    "gryllidae" : ["Bug/Gryllidae-1.jpeg","Bug/Gryllidae-2.jpeg","Bug/Gryllidae-3.jpeg","Bug/Gryllidae-4.jpeg","Bug/Gryllidae-5.jpeg","Bug/Gryllidae-6.jpeg","Bug/Gryllidae-7.jpeg","Bug/Gryllidae-8.jpeg","Bug/Gryllidae-9.jpeg","Bug/Gryllidae-0.jpeg"],
    "gryllotalpidae" : ["Bug/Gryllotalpidae-1.jpeg","Bug/Gryllotalpidae-2.jpeg","Bug/Gryllotalpidae-3.jpeg","Bug/Gryllotalpidae-4.jpeg","Bug/Gryllotalpidae-5.jpeg","Bug/Gryllotalpidae-6.jpeg","Bug/Gryllotalpidae-7.jpeg","Bug/Gryllotalpidae-8.jpeg","Bug/Gryllotalpidae-9.jpeg","Bug/Gryllotalpidae-0.jpeg"],
    "phasmatodea" : ["Bug/Phasmatodea-1.jpeg","Bug/Phasmatodea-2.jpeg","Bug/Phasmatodea-3.jpeg","Bug/Phasmatodea-4.jpeg","Bug/Phasmatodea-5.jpeg","Bug/Phasmatodea-6.jpeg","Bug/Phasmatodea-7.jpeg","Bug/Phasmatodea-8.jpeg","Bug/Phasmatodea-9.jpeg","Bug/Phasmatodea-0.jpeg"],
    "psocoptera" : ["Bug/Psocoptera-1.jpeg","Bug/Psocoptera-2.jpeg","Bug/Psocoptera-3.jpeg","Bug/Psocoptera-4.jpeg","Bug/Psocoptera-5.jpeg","Bug/Psocoptera-6.jpeg","Bug/Psocoptera-7.jpeg","Bug/Psocoptera-8.jpeg","Bug/Psocoptera-9.jpeg","Bug/Psocoptera-0.jpeg"],
    "mallophaga" : ["Bug/Mallophaga-1.jpeg","Bug/Mallophaga-2.jpeg","Bug/Mallophaga-3.jpeg","Bug/Mallophaga-4.jpeg","Bug/Mallophaga-5.jpeg","Bug/Mallophaga-6.jpeg","Bug/Mallophaga-7.jpeg","Bug/Mallophaga-8.jpeg","Bug/Mallophaga-9.jpeg","Bug/Mallophaga-0.jpeg"],
    "anoplura" : ["Bug/Anoplura-1.jpeg","Bug/Anoplura-2.jpeg","Bug/Anoplura-3.jpeg","Bug/Anoplura-4.jpeg","Bug/Anoplura-5.jpeg","Bug/Anoplura-6.jpeg","Bug/Anoplura-7.jpeg","Bug/Anoplura-8.jpeg","Bug/Anoplura-9.jpeg","Bug/Anoplura-0.jpeg"],
    "hemiptera" : ["Bug/Hemiptera-1.jpeg","Bug/Hemiptera-2.jpeg","Bug/Hemiptera-3.jpeg","Bug/Hemiptera-4.jpeg","Bug/Hemiptera-5.jpeg","Bug/Hemiptera-6.jpeg","Bug/Hemiptera-7.jpeg","Bug/Hemiptera-8.jpeg","Bug/Hemiptera-9.jpeg","Bug/Hemiptera-0.jpeg"],
    "corixidae" : ["Bug/Corixidae-1.jpeg","Bug/Corixidae-2.jpeg","Bug/Corixidae-3.jpeg","Bug/Corixidae-4.jpeg","Bug/Corixidae-5.jpeg","Bug/Corixidae-6.jpeg","Bug/Corixidae-7.jpeg","Bug/Corixidae-8.jpeg","Bug/Corixidae-9.jpeg","Bug/Corixidae-0.jpeg"],
    "notonectidae" : ["Bug/Notonectidae-1.jpeg","Bug/Notonectidae-2.jpeg","Bug/Notonectidae-3.jpeg","Bug/Notonectidae-4.jpeg","Bug/Notonectidae-5.jpeg","Bug/Notonectidae-6.jpeg","Bug/Notonectidae-7.jpeg","Bug/Notonectidae-8.jpeg","Bug/Notonectidae-9.jpeg","Bug/Notonectidae-0.jpeg"],
    "belostomatidae" : ["Bug/Belostomatidae-1.jpeg","Bug/Belostomatidae-2.jpeg","Bug/Belostomatidae-3.jpeg","Bug/Belostomatidae-4.jpeg","Bug/Belostomatidae-5.jpeg","Bug/Belostomatidae-6.jpeg","Bug/Belostomatidae-7.jpeg","Bug/Belostomatidae-8.jpeg","Bug/Belostomatidae-9.jpeg","Bug/Belostomatidae-0.jpeg"],
    "nepidae" : ["Bug/Nepidae-1.jpeg","Bug/Nepidae-2.jpeg","Bug/Nepidae-3.jpeg","Bug/Nepidae-4.jpeg","Bug/Nepidae-5.jpeg","Bug/Nepidae-6.jpeg","Bug/Nepidae-7.jpeg","Bug/Nepidae-8.jpeg","Bug/Nepidae-9.jpeg","Bug/Nepidae-0.jpeg"],
    "gelastocoridae" : ["Bug/Gelastocoridae-1.jpeg","Bug/Gelastocoridae-2.jpeg","Bug/Gelastocoridae-3.jpeg","Bug/Gelastocoridae-4.jpeg","Bug/Gelastocoridae-5.jpeg","Bug/Gelastocoridae-6.jpeg","Bug/Gelastocoridae-7.jpeg","Bug/Gelastocoridae-8.jpeg","Bug/Gelastocoridae-9.jpeg","Bug/Gelastocoridae-0.jpeg"],
    "thysanoptera" : ["Bug/Thysanoptera-1.jpeg","Bug/Thysanoptera-2.jpeg","Bug/Thysanoptera-3.jpeg","Bug/Thysanoptera-4.jpeg","Bug/Thysanoptera-5.jpeg","Bug/Thysanoptera-6.jpeg","Bug/Thysanoptera-7.jpeg","Bug/Thysanoptera-8.jpeg","Bug/Thysanoptera-9.jpeg","Bug/Thysanoptera-0.jpeg"],
    "diptera" : ["Bug/Diptera-1.jpeg","Bug/Diptera-2.jpeg","Bug/Diptera-3.jpeg","Bug/Diptera-4.jpeg","Bug/Diptera-5.jpeg","Bug/Diptera-6.jpeg","Bug/Diptera-7.jpeg","Bug/Diptera-8.jpeg","Bug/Diptera-9.jpeg","Bug/Diptera-0.jpeg"],
    "tipulidae" : ["Bug/Tipulidae-1.jpeg","Bug/Tipulidae-2.jpeg","Bug/Tipulidae-3.jpeg","Bug/Tipulidae-4.jpeg","Bug/Tipulidae-5.jpeg","Bug/Tipulidae-6.jpeg","Bug/Tipulidae-7.jpeg","Bug/Tipulidae-8.jpeg","Bug/Tipulidae-9.jpeg","Bug/Tipulidae-0.jpeg"],
    "culicidae" : ["Bug/Culicidae-1.jpeg","Bug/Culicidae-2.jpeg","Bug/Culicidae-3.jpeg","Bug/Culicidae-4.jpeg","Bug/Culicidae-5.jpeg","Bug/Culicidae-6.jpeg","Bug/Culicidae-7.jpeg","Bug/Culicidae-8.jpeg","Bug/Culicidae-9.jpeg","Bug/Culicidae-0.jpeg"],
    "chironomidae" : ["Bug/Chironomidae-1.jpeg","Bug/Chironomidae-2.jpeg","Bug/Chironomidae-3.jpeg","Bug/Chironomidae-4.jpeg","Bug/Chironomidae-5.jpeg","Bug/Chironomidae-6.jpeg","Bug/Chironomidae-7.jpeg","Bug/Chironomidae-8.jpeg","Bug/Chironomidae-9.jpeg","Bug/Chironomidae-0.jpeg"],
    "simuliidae" : ["Bug/Simuliidae-1.jpeg","Bug/Simuliidae-2.jpeg","Bug/Simuliidae-3.jpeg","Bug/Simuliidae-4.jpeg","Bug/Simuliidae-5.jpeg","Bug/Simuliidae-6.jpeg","Bug/Simuliidae-7.jpeg","Bug/Simuliidae-8.jpeg","Bug/Simuliidae-9.jpeg","Bug/Simuliidae-0.jpeg"],
    "stratiomyidae" : ["Bug/Stratiomyidae-1.jpeg","Bug/Stratiomyidae-2.jpeg","Bug/Stratiomyidae-3.jpeg","Bug/Stratiomyidae-4.jpeg","Bug/Stratiomyidae-5.jpeg","Bug/Stratiomyidae-6.jpeg","Bug/Stratiomyidae-7.jpeg","Bug/Stratiomyidae-8.jpeg","Bug/Stratiomyidae-9.jpeg","Bug/Stratiomyidae-0.jpeg"],
    "tabanidae" : ["Bug/Tabanidae-1.jpeg","Bug/Tabanidae-2.jpeg","Bug/Tabanidae-3.jpeg","Bug/Tabanidae-4.jpeg","Bug/Tabanidae-5.jpeg","Bug/Tabanidae-6.jpeg","Bug/Tabanidae-7.jpeg","Bug/Tabanidae-8.jpeg","Bug/Tabanidae-9.jpeg","Bug/Tabanidae-0.jpeg"],
    "asilidae" : ["Bug/Asilidae-1.jpeg","Bug/Asilidae-2.jpeg","Bug/Asilidae-3.jpeg","Bug/Asilidae-4.jpeg","Bug/Asilidae-5.jpeg","Bug/Asilidae-6.jpeg","Bug/Asilidae-7.jpeg","Bug/Asilidae-8.jpeg","Bug/Asilidae-9.jpeg","Bug/Asilidae-0.jpeg"],
    "bombyliidae" : ["Bug/Bombyliidae-1.jpeg","Bug/Bombyliidae-2.jpeg","Bug/Bombyliidae-3.jpeg","Bug/Bombyliidae-4.jpeg","Bug/Bombyliidae-5.jpeg","Bug/Bombyliidae-6.jpeg","Bug/Bombyliidae-7.jpeg","Bug/Bombyliidae-8.jpeg","Bug/Bombyliidae-9.jpeg","Bug/Bombyliidae-0.jpeg"],
    "syrphidae" : ["Bug/Syrphidae-1.jpeg","Bug/Syrphidae-2.jpeg","Bug/Syrphidae-3.jpeg","Bug/Syrphidae-4.jpeg","Bug/Syrphidae-5.jpeg","Bug/Syrphidae-6.jpeg","Bug/Syrphidae-7.jpeg","Bug/Syrphidae-8.jpeg","Bug/Syrphidae-9.jpeg","Bug/Syrphidae-0.jpeg"],
    "tephritidae" : ["Bug/Tephritidae-1.jpeg","Bug/Tephritidae-2.jpeg","Bug/Tephritidae-3.jpeg","Bug/Tephritidae-4.jpeg","Bug/Tephritidae-5.jpeg","Bug/Tephritidae-6.jpeg","Bug/Tephritidae-7.jpeg","Bug/Tephritidae-8.jpeg","Bug/Tephritidae-9.jpeg","Bug/Tephritidae-0.jpeg"],
    "drosophilidae" : ["Bug/Drosophilidae-1.jpeg","Bug/Drosophilidae-2.jpeg","Bug/Drosophilidae-3.jpeg","Bug/Drosophilidae-4.jpeg","Bug/Drosophilidae-5.jpeg","Bug/Drosophilidae-6.jpeg","Bug/Drosophilidae-7.jpeg","Bug/Drosophilidae-8.jpeg","Bug/Drosophilidae-9.jpeg","Bug/Drosophilidae-0.jpeg"],
    "megachilidae" : ["Bug/Megachilidae-1.jpeg","Bug/Megachilidae-2.jpeg","Bug/Megachilidae-3.jpeg","Bug/Megachilidae-4.jpeg","Bug/Megachilidae-5.jpeg","Bug/Megachilidae-6.jpeg","Bug/Megachilidae-7.jpeg","Bug/Megachilidae-8.jpeg","Bug/Megachilidae-9.jpeg","Bug/Megachilidae-0.jpeg"],
    "apidae" : ["Bug/Apidae-1.jpeg","Bug/Apidae-2.jpeg","Bug/Apidae-3.jpeg","Bug/Apidae-4.jpeg","Bug/Apidae-5.jpeg","Bug/Apidae-6.jpeg","Bug/Apidae-7.jpeg","Bug/Apidae-8.jpeg","Bug/Apidae-9.jpeg","Bug/Apidae-0.jpeg"],
    "gerridae" : ["Bug/Gerridae-1.jpeg","Bug/Gerridae-2.jpeg","Bug/Gerridae-3.jpeg","Bug/Gerridae-4.jpeg","Bug/Gerridae-5.jpeg","Bug/Gerridae-6.jpeg","Bug/Gerridae-7.jpeg","Bug/Gerridae-8.jpeg","Bug/Gerridae-9.jpeg","Bug/Gerridae-0.jpeg"]
}

all_orders = list(bugs.keys())

def ask_question():
    correct_order = random.choice(all_orders)
    image_name = random.choice(bugs[correct_order])
    img = plt.imread(image_name)
    plt.imshow(img)
    plt.show()

    return correct_order.lower()

def distance(word1, word2):
    width = len(word2) + 1
    height = len(word1)

    prev_row = list(range(width - 1, -1, -1))

    for i in range(len(word1) - 1, -1, -1):
        row = [0] * width
        row[-1] = height - i
        for j in range(width - 2, -1, -1):
            insert = 1 + row[j + 1]
            delete = 1 + prev_row[j]
            replace = 1 + prev_row[j + 1]
            if word1[i] == word2[j]:
                replace -= 1

            row[j] = min(insert, delete, replace)

        prev_row = row

    return prev_row[0]

current_answer = ask_question()
while True:
    guess = input("What is the order of this bug? [Type help for more options] > ").strip().lower()

    if guess == "help":
        print("Type 'answer' to view the answer, 'skip' to skip and 'stop' to stop.")
    elif guess == "answer":
        print(f"The correct answer was {current_answer}.")
        current_answer = ask_question()
    elif guess == "skip":
        print(f"Skipped.")
        current_answer = ask_question()
    elif guess == "stop":
        print("Make sure to keep studying entomology in your free time.")
        break
    else:
        if guess == current_answer:
            print("Correct!")
            current_answer = ask_question()
        else:
            print("Incorrect answer.")
            closest = min(all_orders, key= lambda x: distance(x, guess))
            print(f"Did you accidentally misspell '{closest}'?")