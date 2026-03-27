groupmates = [
    {
        "name": "Алексей",
        "group": "ИС-101",
        "age": 19,
        "marks": [4, 5, 4, 5, 5]
    },
    {
        "name": "Екатерина",
        "group": "ИС-102",
        "age": 18,
        "marks": [3, 4, 3, 4, 3]
    },
    {
        "name": "Иван",
        "group": "ИС-101",
        "age": 19,
        "marks": [4, 4, 5, 4, 5]
    },
    {
        "name": "Мария",
        "group": "ИС-102",
        "age": 18,
        "marks": [5, 5, 5, 4, 5]
    },
    {
        "name": "Дмитрий",
        "group": "ИС-103",
        "age": 20,
        "marks": [4, 3, 4, 4, 4]
    }
]


def print_students(students):
    print("Имя студента".ljust(15),
          "Группа".ljust(10),
          "Возраст".ljust(10),
          "Оценки")

    for student in students:
        print(student["name"].ljust(15),
              student["group"].ljust(10),
              str(student["age"]).ljust(10),
              str(student["marks"]))
    print()


def average(marks):
    return sum(marks) / len(marks)


def filter_students(students, avg_score):
    result = []
    for student in students:
        if average(student["marks"]) > avg_score:
            result.append(student)
    return result


print("Все студенты:")
print_students(groupmates)

print("Студенты со средним баллом выше 4:")
filtered = filter_students(groupmates, 4)
print_students(filtered)