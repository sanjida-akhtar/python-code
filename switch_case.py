lang =  input("Which programming language do you want to learn? ")

match lang:
    case "Javascript":
        print("You can be a web developer.")
    case "Python":
        print("You can be a data scientist.")
    case "PHP":
        print("You can be a backend developer.")
    case "Solidity":
        print("You can be a blockchain developer")
    case "Java":
        print("You can be a mobile app developer.")
    case _:
        print("The language doesn't matter, what matters is solving problems.")