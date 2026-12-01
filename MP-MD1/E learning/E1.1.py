class Trainer:
    def __init__(self, name, speciality):
        self.name = name
        self.speciality = speciality

    def __repr__(self):
        return f"Trainer(name={self.name}, speciality={self.speciality})"


trainer = Trainer("Anita Sharma", "Artisan Bread")

print(trainer)
print(trainer.name)
print(trainer.speciality)
