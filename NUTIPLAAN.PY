ylesanded = []


while True:
    print("\n========================")
    print("       NUTIPLAAN")
    print("========================")
    print("1. Lisa uus ülesanne")
    print("2. Vaata ülesandeid")
    print("3. Märgi ülesanne tehtuks")
    print("4. Muuda ülesannet")
    print("5. Kustuta ülesanne")
    print("6. Välju programmist")


    valik = input("Vali tegevus (1-6): ")


    # Ülesande lisamine
    if valik == "1":
        nimi = input("Sisesta ülesande nimi: ")
        tahtaeg = input("Sisesta tähtaeg: ")
        prioriteet = input("Sisesta prioriteet (madal/keskmine/kõrge): ")


        uus_ylesanne = {
            "nimi": nimi,
            "tahtaeg": tahtaeg,
            "prioriteet": prioriteet,
            "tehtud": False
        }


        ylesanded.append(uus_ylesanne)
        print("Ülesanne lisati edukalt!")


    # Ülesannete vaatamine
    elif valik == "2":
        if len(ylesanded) == 0:
            print("Ülesandeid veel ei ole.")
        else:
            print("\nSINU ÜLESANDED:")


            for i, ylesanne in enumerate(ylesanded):
                if ylesanne["tehtud"]:
                    staatus = "Tehtud"
                else:
                    staatus = "Tegemata"


                print("\n", i + 1, ".", ylesanne["nimi"])
                print("Tähtaeg:", ylesanne["tahtaeg"])
                print("Prioriteet:", ylesanne["prioriteet"])
                print("Staatus:", staatus)


    # Ülesande tehtuks märkimine
    elif valik == "3":
        for i, ylesanne in enumerate(ylesanded):
            print(i + 1, ".", ylesanne["nimi"])


        if len(ylesanded) > 0:
            nr = int(input("Millise ülesande märkida tehtuks? "))


            if 1 <= nr <= len(ylesanded):
                ylesanded[nr - 1]["tehtud"] = True
                print("Ülesanne märgiti tehtuks!")
            else:
                print("Sellist ülesannet ei leitud.")
        else:
            print("Ülesandeid ei ole.")


    # Ülesande muutmine
    elif valik == "4":
        for i, ylesanne in enumerate(ylesanded):
            print(i + 1, ".", ylesanne["nimi"])


        if len(ylesanded) > 0:
            nr = int(input("Millist ülesannet soovid muuta? "))


            if 1 <= nr <= len(ylesanded):
                ylesanne = ylesanded[nr - 1]


                ylesanne["nimi"] = input("Uus nimi: ")
                ylesanne["tahtaeg"] = input("Uus tähtaeg: ")
                ylesanne["prioriteet"] = input("Uus prioriteet: ")


                print("Ülesanne muudetud!")
            else:
                print("Sellist ülesannet ei leitud.")
        else:
            print("Ülesandeid ei ole.")


    # Ülesande kustutamine
    elif valik == "5":
        for i, ylesanne in enumerate(ylesanded):
            print(i + 1, ".", ylesanne["nimi"])


        if len(ylesanded) > 0:
            nr = int(input("Millise ülesande soovid kustutada? "))


            if 1 <= nr <= len(ylesanded):
                kustutatud = ylesanded.pop(nr - 1)
                print("Kustutati:", kustutatud["nimi"])
            else:
                print("Sellist ülesannet ei leitud.")
        else:
            print("Ülesandeid ei ole.")


    # Programmist väljumine
    elif valik == "6":
        print("Aitäh, et kasutasid Nutiplaani!")
        break


    else:
        print("Vale valik! Proovi uuesti.")