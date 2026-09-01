class User:
    def __init__(self, first_name, last_name, age, gender, height, genotype):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.gender = gender
        self.height = height
        self.genotype = genotype
        self.login_attempts = 0

    def describe_user(self):
        print(f"First name: {self.first_name}")
        print(f"Last name: {self.last_name}")
        print(f"Age: {self.age}")
        print(f"Gender: {self.gender}")
        print(f"Height: {self.height}")
        print(f"Genotype: {self.genotype}")

    def greet_user(self):
        print(
            f"Hello, {self.first_name} {self.last_name}! "
            f"{self.age} years old. {self.gender} with "
            f"{self.height} cm and {self.genotype} genotype."
        )

    def increment_login_attempts(self):
        self.login_attempts += 1

    def reset_login_attempts(self):
        self.login_attempts = 0


class Privileges:
    def __init__(self, privileges):
        self.privileges = privileges

    def show_privileges(self):
        print("Privileges:")
        for privilege in self.privileges:
            print(f"  - {privilege}")


class Admin(User):
    def __init__(self, first_name, last_name, age, gender, height, genotype, privileges):
        super().__init__(first_name, last_name, age, gender, height, genotype)
        self.privileges = Privileges(privileges)

