from abc import ABC, abstractmethod

class Character(ABC):
    @abstractmethod
    def __init__(self,name):
        self.name = name
        self.strength = 10
        self.magic = 10
        self.vit = 10

    @abstractmethod
    def attack(self):
        pass


class Warrior(Character):
    
    def __init__(self,name):
        super().__init__(name)
        self.strength += 30
        self.vit +=20

    def attack(self):
        return "attack with sword"


class Mage(Character):

    def __init__(self,name):
        super().__init__(name)
        self.magic += 40

    def attack(self):
        return "Fireball"
    

class MagicKnight(Warrior,Mage):
    def __init__(self,name):
        super().__init__(name)

    def attack(self):
        return "Fire Sword"


def character_selection():
    classes = ["warrior", "mage", "magicknight"]
    name = input("write a name: ").strip()
    
    if name == "":
        raise ValueError ("Character name cannot be empty")
    
    selected_info = []
    
    class_type = input(f"select a class of {classes}: ")

    if class_type.lower().strip() not in classes:
        raise ValueError ("Class selected not valid")

    else:
        selected_info.append(name)
        selected_info.append(class_type)
        return selected_info

def character_creation(character):

    if character[1].lower().strip() == "warrior":
        fighter_instance = Warrior(character[0])

    elif character[1].lower().strip() == "mage":
            fighter_instance = Mage(character[0])

    elif character[1].lower().strip() == "magicknight":
            fighter_instance = MagicKnight(character[0])
    
    return fighter_instance

def show_info(fighter_instance):
    print(f"Name: {fighter_instance.name}")
    print(f"Strength: {fighter_instance.strength}")
    print(f"Magic: {fighter_instance.magic}")
    print(f"Vitality: {fighter_instance.vit}")
    print(f"Attack move: {fighter_instance.attack()}")


def main():
    try:
        selection = character_selection()
        character = character_creation(selection)

    except ValueError as error:
        print(f"Error: {error}")

    else:
        show_info(character)


if __name__ == "__main__":
    main()