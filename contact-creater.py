#name = [" molecular formula", "emperical formula", " formula mass", "molecular mass", "percent composition"]

#name.append(input("what do you want to addd"))
#name.remove[]
#name.insert(1,"oxidation number of oxygen is -2, but it is - 1 in peroxide reaction and 2 in oxygen difloride and -1/2 in superperoxide")
#print(name)


# creating contact using phython:

def main():
    is_running = True

    while is_running:

        contact = input("write down your contacts please ")
        list = []
        list.append(contact)
        print(f"Here are your current contacts: {list}")

        choice = input("Enter 'A' if you want add more contacts or any other if you don't !")

        if choice.lower() == "a":
            second_round = input("Enter your additional contacts")
            list.append(second_round)
            print(list)
            is_running = False
        else:
            print("Thank you!")
            is_running = False

    print("have a nice time !")

main()





