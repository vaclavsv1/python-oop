class person:

    def __init__(self, id, name, surname, age, gender):
        self.id = id
        self.name = name
        self.surname = surname
        self.age = age
        self.gender = gender


    class student(person):
        def __init__(self, id, name, surname, age, gender, grade, specialization, hobbies):
            super().__init__(id, name, surname, age, gender)
            self.grade = grade  # ročník
            self.specialization = specialization  # zaměření
            self.hobbies = hobbies  # koníčky

    class employee(person):
        def __init__(self, id, name, surname, age, gender, position, salary, department):
            super().__init__(id, name, surname, age, gender)
            self.position = position  # pozice
            self.salary = salary  # plat
            self.department = department  # oddělení
