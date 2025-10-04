class BMW:
    def __init__(self, model):
        self.model = model

    def start_engine(self):
        return f"The BMW {self.model} engine starts with a smooth purr."

    def accelerate(self):
        return f"The BMW {self.model} accelerates with refined power."

    def stop_engine(self):
        return f"The BMW {self.model} engine gracefully shuts down."

class Ferrari:
    def __init__(self, model):
        self.model = model

    def start_engine(self):
        return f"The Ferrari {self.model} engine roars to life!"

    def accelerate(self):
        return f"The Ferrari {self.model} rockets forward with thrilling speed."

    def stop_engine(self):
        return f"The Ferrari {self.model} engine settles with a satisfying thrum."

my_bmw = BMW("M3")
my_ferrari = Ferrari("488 GTB")

cars = [my_bmw, my_ferrari]

for car in cars:
    print(car.start_engine())
    print(car.accelerate())
    print(car.stop_engine())
    print("-" * 20)

def perform_car_actions(car_object):
    print(car_object.start_engine())
    print(car_object.accelerate())
    print(car_object.stop_engine())
    print("=" * 20)

print("\n--- Using a polymorphic function ---")
perform_car_actions(my_bmw)
perform_car_actions(my_ferrari)