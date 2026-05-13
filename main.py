import helper as hp
from StudentService import add,view, remove, update
def main():
    while True:
        choice = hp.menu()

        match choice:
            case "1":
                print("ADD Student")
                add()
            case "2":
                print("Edit Student")
                update()

            case "3":
                print("Remove Student")
                remove()
            case "4":
                print("View Student")
                view()
            case "5":
                print("Search Student")
            case "0":
                print("Exiting .... ")
                break
            case _:
                print("invalid choice try again")

        input("press enter ... ")

main()

