tasks = ["Study Python", "Read a Book"]
while True:
    print("===== TASK MANAGER =====")
    print()
    print()
    print("1. Add a task\n2. Add multiple tasks\n3. Insert a task\n4. Remove a task\n5. Remove by index\n6. Sort tasks\n7. Search for a task\n8. Show all tasks\n0. Exit")
    try:
        choice = int(input("enter your choice : "))
    except ValueError:
        print("error !")
        continue
    match choice:
        case 1:
            new_t = input("enter a new task : ")
            tasks.append(new_t)
            print("successful")
        case 2:
            try :
                count = int(input("Enter the desired number of tasks : "))
                if count >0 :
                    for i in range(count):
                        new = input("enter the new task : ")
                        tasks.append(new)
                    print("successful")
                else :
                    print("You must enter a number greater than zero.")
                    continue
            except ValueError :
                print("enror")
                continue
        case 3:

            print(tasks)
            neww = input("enter a new task : ")
            try :
                inx = int(input("Where would you like it to be added : "))
                if inx > 0 and inx <= len(tasks)+1:
                    tasks.insert(inx-1, neww)
                else:
                    print("not available ! ")
            except ValueError :
                print("enror")
                continue
        case 4:

            delete = input("enter a task : ")
            if delete in tasks:
                tasks.remove(delete)
            else:
                print("This task is not in the list ! ")
        case 5:

            print(tasks)
            print()
            try:
                index = int(input("Which slot do you want to be cleared : "))
                if index > 0 and index <= len(tasks):
                    tasks.pop(index-1)
                else:
                    print("not available !")
            except ValueError :
                print("error")
                continue
        case 6:

            try :
                choice = int(input("Do you want the alphabetical sorting to be descending or ascending?(1 or 0 ) "))
                match choice:
                        case 1:
                            tasks.sort()
                            print(tasks)
                        case 0:
                            tasks.sort(reverse=True)
                            print(tasks)
                        case _:
                            print("not available ! ")
            except ValueError :
                print("error")
                continue
        case 7:

            searchtask = input("enter the task : ")
            if searchtask in tasks:
                print(
                    f"{searchtask} It is situated in the position of {(tasks.index(searchtask))+1}")
            else:
                print("this task isn't available in list !")
        case 8:

            for i in range(len(tasks)):
                print(f"{i+1}.{tasks[i]}")
        case 0:

            break
        case _:

            print("Invalid choice!")
