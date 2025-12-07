import csv
import random
from faker import Faker
import datetime

fake = Faker('uk_UA')

middle_names_male = [
    "Олександрович", "Іванович", "Петрович", "Сергійович", "Миколайович", 
    "Володимирович", "Андрійович", "Дмитрович", "Олексійович", "Максимович",
    "Євгенович", "Юрійович", "Вікторович", "Олегович", "Васильович",
    "Степанович", "Анатолійович", "Григорович", "Павлович", "Романович", "Богданович"
]

middle_names_female = [
    "Олександрівна", "Іванівна", "Петрівна", "Сергіївна", "Миколаївна", 
    "Володимирівна", "Андріївна", "Дмитрівна", "Олексіївна", "Максимівна",
    "Євгенівна", "Юріївна", "Вікторівна", "Олегівна", "Василівна",
    "Степанівна", "Анатоліївна", "Григорівна", "Павлівна", "Романівна", "Богданівна"
]

def generate_employees(filename='employees.csv', count=2000):
    with open(filename, mode='w', encoding='utf-8', newline='') as file:
        writer = csv.writer(file)
        # Заголовки таблиці
        writer.writerow(["ID", "Прізвище", "Ім'я", "По батькові", "Стать", "Дата народження", "Посада", "Місто", "Адреса", "Телефон", "Email"])

        for i in range(1, count + 1):
            if random.random() <= 0.6:
                gender = 'Чоловік'
                first_name = fake.first_name_male()
                last_name = fake.last_name_male()
                middle_name = random.choice(middle_names_male)
            else:
                gender = 'Жінка'
                first_name = fake.first_name_female()
                last_name = fake.last_name_female()
                middle_name = random.choice(middle_names_female)

            start_date = datetime.date(1938, 1, 1)
            end_date = datetime.date(2008, 12, 31)
            birth_date = fake.date_between(start_date=start_date, end_date=end_date)

            job = fake.job()
            city = fake.city()
            address = fake.address().replace('\n', ', ')
            phone = fake.phone_number()
            email = fake.email()

            writer.writerow([i, last_name, first_name, middle_name, gender, birth_date, job, city, address, phone, email])
    
    print("CSV файл успішно згенеровано.")

if __name__ == "__main__":
    generate_employees()