# notebook={"a":1,"b":2,"c":3,"d":4,"e":5}
notebook={}
Exit=False

while Exit==False:
    print('\n>>> MENU <<<\n[1] - Create a new note/Rewrite one. [2] - Check Notes and read one. [3] - Delete entry. [4] - Exit. ')
    Text = ""
    Action=int(input("\nEnter your action: "))
    if Action==4:
        Exit=True
    elif Action==1:
        key=str(input("Header: "))
        value=str(input("Text: "))
        notebook[key]=value
    elif Action==2:
        for i in notebook:
            Text += i + "; "
        print(Text)
        choice = str(input("\nEnter your choice (what to read?): "))
        for index, i in enumerate(notebook):
            if choice == i:
                print(notebook[i])
            elif index == len(notebook)-1 and choice!=i:
                print("Invalid choice. This doesn't exist.")
    elif Action==3:
        for i in notebook:
            Text += i + "; "
        print(Text)
        choice = str(input("\nEnter your choice (what to delete?): "))
        for index, i in enumerate(notebook):
            if choice == i:
                print(f"{i} is deleted")
                notebook.pop(i)
                break
            elif index == len(notebook)-1 and choice!=i:
                print("Invalid choice. This doesn't exist.")
    else:
        print("Invalid action. Enter number in range 1-4.")



