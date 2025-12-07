import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

def calculate_age(birth_date):
    today = datetime.today()
    born = pd.to_datetime(birth_date)
    return today.year - born.year - ((today.month, today.day) < (born.month, born.day))

def analyze_csv(filename='employees.csv'):
    try:
        df = pd.read_csv(filename)
        print("Ok")
        
        df['Вік'] = df['Дата народження'].apply(calculate_age)
        
        gender_counts = df['Стать'].value_counts()
        print("\n--- Кількість співробітників за статтю ---")
        print(gender_counts)
        
        plt.figure(figsize=(6, 6))
        gender_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['skyblue', 'pink'])
        plt.title('Розподіл співробітників за статтю')
        plt.ylabel('')
        plt.show()

        def get_category(age):
            if age < 18: return 'younger_18'
            elif 18 <= age <= 45: return '18-45'
            elif 45 < age <= 70: return '45-70'
            else: return 'older_70'

        df['Category'] = df['Вік'].apply(get_category)
        age_counts = df['Category'].value_counts()
        
        print("\n--- Кількість співробітників за віковими категоріями ---")
        print(age_counts)
        
        plt.figure(figsize=(8, 5))
        age_counts.plot(kind='bar', color='green')
        plt.title('Розподіл співробітників за віком')
        plt.xlabel('Категорія')
        plt.ylabel('Кількість')
        plt.xticks(rotation=0)
        plt.show()

        gender_age_counts = df.groupby(['Category', 'Стать']).size().unstack()
        print("\n--- Кількість співробітників статі за віковими категоріями ---")
        print(gender_age_counts)
        
        gender_age_counts.plot(kind='bar', figsize=(10, 6), color=['pink', 'skyblue'])
        plt.title('Розподіл статі у вікових категоріях')
        plt.xlabel('Категорія віку')
        plt.ylabel('Кількість')
        plt.xticks(rotation=0)
        plt.legend(title='Стать')
        plt.show()

    except FileNotFoundError:
        print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV.")
    except Exception as e:
        print(f"Виникла помилка: {e}")

if __name__ == "__main__":
    analyze_csv()