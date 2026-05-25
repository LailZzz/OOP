import random
from abc import ABC, abstractmethod

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            return amount
        else:
            return "Insufficient funds"

    def get_balance(self):
        return self.__balance


class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_info(self):
        return f"{self.brand} {self.model}"
    
    def start_engine(self):
        return f"Vehicle {self.brand} {self.model} engine started."


class Car(Vehicle):
    def __init__(self, brand, model, seats):
        super().__init__(brand, model)
        self.seats = seats

    def display_info(self):
        return f"{super().display_info()}, Seats: {self.seats}"


class Item(ABC):
    def __init__(self, name: str, health=300):
        self.name = name
        self.health = health
    
    @abstractmethod
    def attack(self, another_item):
        pass

    @abstractmethod
    def buff(self):
        pass


class Sword(Item): 
    def __init__(self, name, attack_power: int):
        super().__init__(name=name) 
        self.__attack_power = attack_power 
        self._sharp = 0
    
    def attack(self, another_item: Item): 
        current_attack = self.__attack_power + self._sharp + random.randint(0, 10)
        another_item.health -= current_attack
        return f"{self.name} attacks and deals {current_attack} damage. Enemy HP: {another_item.health}"
    
    def buff(self):
        self._sharp += 12
        return f"{self.name} sharpens the blade. Sharpness increased by 12."

    @property
    def get_attack_power(self):
        return self.__attack_power + self._sharp


class Axe(Item): 
    def __init__(self, name, attack_power: int):
        super().__init__(name=name) 
        self.__attack_power = attack_power 
        self._bonus_damage = 0
    
    def attack(self, another_item: Item):  
        current_attack = self.__attack_power + self._bonus_damage + random.randint(0, 20)
        another_item.health -= current_attack
        self._bonus_damage = 0 
        return f"{self.name} swings and deals {current_attack} damage. Enemy HP: {another_item.health}"

    def buff(self):
        self._bonus_damage += 20
        return f"{self.name} accumulates rage. Next attack bonus: +20."

    @property
    def get_attack_power(self):
        return self.__attack_power + self._bonus_damage


class Bow(Item):
    def __init__(self, name, attack_power: int, range_power: int):
        super().__init__(name=name)
        self.__attack_power = attack_power
        self.range_power = range_power  

    def attack(self, another_item: Item):
        current_attack = self.__attack_power + random.randint(5, 15) + self.range_power
        another_item.health -= current_attack
        return f"{self.name} shoots an arrow and deals {current_attack} damage. Enemy HP: {another_item.health}"

    def buff(self):
        self.range_power += 10
        return f"{self.name} reloads and moves back. Range power increased by 10."

    @property
    def get_attack_power(self):
        return self.__attack_power + self.range_power


def run_theoretical_tests():
    account = BankAccount("Bohdan", 1000)
    for _ in range(3):
        amount = random.randint(100, 300)
        if random.choice([True, False]):
            account.deposit(amount)
        else:
            account.withdraw(amount)
            
    my_car = Car("Toyota", "Camry", 5)
    my_car.start_engine()


def generate_random_weapon(owner_label):
    weapon_choice = random.choice(['Sword', 'Axe', 'Bow'])
    
    if weapon_choice == 'Sword':
        return Sword(f"Sword ({owner_label})", random.randint(30, 40))
    elif weapon_choice == 'Axe':
        return Axe(f"Axe ({owner_label})", random.randint(25, 35))
    elif weapon_choice == 'Bow':
        return Bow(f"Bow ({owner_label})", random.randint(20, 30), range_power=random.randint(5, 15))


def play_game():
    player = generate_random_weapon("Player")
    enemy = generate_random_weapon("Computer")
    
    print(f"Your weapon: {player.name} (HP: {player.health})")
    print(f"Enemy weapon: {enemy.name} (HP: {enemy.health})")

    round_count = 1
    while player.health > 0 and enemy.health > 0:
        print(f"\n--- Round {round_count} ---")
        print(f"Your HP: {player.health} | Enemy HP: {enemy.health}")
        
        print("Choose action:")
        print("1. Attack")
        print("2. Buff / Reload")
        
        choice = input("Enter 1 or 2: ").strip()
        
        if choice == "1":
            print(player.attack(enemy))
        elif choice == "2":
            print(player.buff())
        else:
            print("Invalid choice. Turn skipped.")
        
        if enemy.health <= 0:
            break
            
        if random.random() < 0.3:
            print(enemy.buff())
        else:
            print(enemy.attack(player))
            
        round_count += 1

    print("\n=== Game Over ===")
    if player.health > 0:
        print("Victory! You won.")
    else:
        print("Defeat. Computer won.")


if __name__ == "__main__":
    run_theoretical_tests()
    play_game()