import os 
import requests

os.system('clear')

def showPlanets():
    url = "https://api.le-systeme-solaire.net/rest/bodies/?filter[]=isPlanet,eq,true"
    data = requests.get(url).json()
    print("\n::: PLANETS :::")
    for b in data.get("bodies", []):
        print("-", b["englishName"])
    input("\nPress Enter to continue...")

def showMoons():
    url = "https://api.le-systeme-solaire.net/rest/bodies/?filter[]=isMoon,eq,true"
    data = requests.get(url).json()
    print("\n::: MOONS :::")
    for b in data.get("bodies", [])[:20]:
        print("-", b["englishName"])
    print("... and many more.")
    input("\nPress Enter to continue...")

def showStars():
    url = "https://api.le-systeme-solaire.net/rest/bodies/?filter[]=bodyType,eq,Star"
    data = requests.get(url).json()
    print("\n::: STARS :::")
    for b in data.get("bodies", []):
        print("-", b["englishName"])
    input("\nPress Enter to continue...")

def showAsteroid():
    url = "https://api.le-systeme-solaire.net/rest/bodies/?filter[]=isAsteroid,eq,true"
    data = requests.get(url).json()
    print("\n::: ASTEROIDS :::")
    for b in data.get("bodies", [])[:20]:
        print("-", b["englishName"])
    print("... and many more.")
    input("\nPress Enter to continue...")

def showComets():
    url = "https://api.le-systeme-solaire.net/rest/bodies/?filter[]=isComet,eq,true"
    data = requests.get(url).json()
    print("\n::: COMETS :::")
    for b in data.get("bodies", [])[:20]:
        print("-", b["englishName"])
    print("... and many more.")
    input("\nPress Enter to continue...")

def mainMenu():
    while True:
        os.system('clear')
        print("\n:::: MAIN MENU ::::")
        print("1. Planets")
        print("2. Moons")
        print("3. Stars")
        print("4. Asteroids")
        print("5. Comets")
        print("6. Exit")

        choice = input("Choose an option: ")
        
        if choice == "1":
            showPlanets()
        elif choice == "2":
            showMoons()
        elif choice == "3":
            showStars()
        elif choice == "4":
            showAsteroid()
        elif choice == "5":
            showComets()        
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid option")
            input("\nPress Enter to continue...")

mainMenu()