#anime list
shonen = []
adventure = []
isekai = []
sci_fi = []
mystery = []

while True:
    answer = input("Do you like to read or watch anime? yes/no -->  ").lower()

    if answer == 'yes':
        print("what type of anime do you watch or read? ")
        print("1 shonen \n2 adventure \n3 isekai \n4 sci_fi \n5 mystery")

        choice = int(input(" what is it? --->  "))

        if choice == 1:
            print("SHONEN")
            title = input("what is the title of that anime? -->  ")
            shonen.append(title)
            print(" list of shonen")
            print(shonen)
            delete = input("Do you wish to delete any title? yes/no -->  ").lower()
            if delete == "yes":
                del_title = input("what title do you wish to delete? -->  ")
                if del_title in shonen:
                    shonen.remove(del_title)
                    print("title deleted")
                    print(shonen)
                else:
                    print("title not found")
                    print(shonen)
            con = input("Do you wish to continue? yes/no -->  ").lower()
            if con == "yes":
                continue
            else:
                break

        elif choice == 2:
            print("adventure")
            title = input("what is the title of that anime? -->  ")
            adventure.append(title)
            print(" list of adventure")
            print(adventure)
            delete = input("Do you wish to delete any title? yes/no -->  ").lower()
            if delete == "yes":
                del_title = input("what title do you wish to delete? -->  ")
                if del_title in adventure:
                    adventure.remove(del_title)
                    print("title deleted")
                    print(adventure)
                else:
                    print("title not found")
                    print(adventure)
            con = input("Do you wish to continue? yes/no -->  ").lower()
            if con == "yes":
                continue
            else:
                break

        elif choice == 3:
            print("isekai")
            title = input("what is the title of that anime? -->  ")
            isekai.append(title)
            print(" list of isekai")
            print(isekai)
            delete = input("Do you wish to delete any title? yes/no -->  ").lower()
            if delete == "yes":
                del_title = input("what title do you wish to delete? -->  ")
                if del_title in isekai:
                    isekai.remove(del_title)
                    print("title deleted")
                    print(isekai)
                else:
                    print("title not found")
                    print(isekai)
            con = input("Do you wish to continue? yes/no -->  ").lower()
            if con == "yes":
                continue
            else:
                break

        elif choice == 4:
            print("sci_fi")
            title = input("what is the title of that anime? -->  ")
            sci_fi.append(title)
            print(" list of sci_fi")
            print(sci_fi)
            delete = input("Do you wish to delete any title? yes/no -->  ").lower()
            if delete == "yes":
                del_title = input("what title do you wish to delete? -->  ")
                if del_title in sci_fi:
                    sci_fi.remove(del_title)
                    print("title deleted")
                    print(sci_fi)
                else:
                    print("title not found")
                    print(sci_fi)
            con = input("Do you wish to continue? yes/no -->  ").lower()
            if con == "yes":
                continue
            else:
                break

        elif choice == 5:
                print("mystery")
                title = input("what is the title of that anime? -->  ")
                mystery.append(title)
                print(" list of mystery")
                print(mystery)
                delete = input("Do you wish to delete any title? yes/no -->  ").lower()
                if delete == "yes":
                    del_title = input("what title do you wish to delete? -->  ")
                    if del_title in mystery:
                        mystery.remove(del_title)
                        print("title deleted")
                        print(mystery)
                    else:
                        print("title not found")
                        print(mystery)
                con = input("Do you wish to continue? yes/no -->  ").lower()
                if con == "yes":
                    continue
                else:
                    break
                
        else:
            print(" INAVLID CHOICE")



