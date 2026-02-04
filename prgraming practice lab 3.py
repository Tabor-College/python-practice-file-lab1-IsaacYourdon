# Isaac Yourdon, Kallen Scott, Joe Stangle

x = True

while x:
    print("1. add feeback")
    print("2. view feedback")
    print("3. analiyze feedback")
    print("4. search feedback")
    print("5. exit")
    choice = int(input("choose what you would like to do: "))

    if choice == 1:
        note = input("Enter note: ").strip().lower()
    
        encrypted = ""
        for ch in note:
            encrypted = encrypted + chr(ord(ch) + 1)

        file = open("feedback_notes.txt", "a")
        file.write(encrypted + "\n")
        file.close()

        print("feedback saved.")
    

    elif choice == 2:
        file = open("feedback_notes.txt", "r")
        
        count = 0
        for line in file:
            decrypted = ""
            for ch in line.strip():
                decrypted = decrypted + chr(ord(ch) - 1)

            print("- " + decrypted)
            count += 1

        file.close()
        print("Total notes:", count)

    elif choice == 3:
        file = open("feedback_notes.txt", "r")

        total_notes = 0
        total_words = 0
        total_charachters = 0

        for line in file:
            decrypted = ""
            for ch in line.strip():
                decrypted += chr(ord(ch)-1)

            print("- " + decrypted)

            total_notes += 1
            total_words += len(decrypted.split())
            total_charachters += len(decrypted)

        file.close()

        print("total notes", total_notes)
        print("total words", total_words)
        print("total chrachters", total_charachters)
            
    elif choice == 4:
        keyword = input("input key word to search: ").lower()
        
        try:
            with open("feedback_notes.txt", "r") as file:
                for line in file:
                    decrypted = ""
                    for ch in line.strip():
                        decrypted += chr(ord(ch) - 1)

                    if keyword in decrypted:
                        print(decrypted)


        except FileNotFoundError:
            print("no feedback found")
            

    elif choice == 5:
        x = False
print("thank you for your feedback")
        
