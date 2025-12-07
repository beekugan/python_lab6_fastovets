import pandas as pd
from datetime import datetime
import os

def calculate_age(birth_date):
    today = datetime.today()
    born = pd.to_datetime(birth_date)
    return today.year - born.year - ((today.month, today.day) < (born.month, born.day))

def create_xlsx_report(csv_file='employees.csv', xlsx_file='employees_report.xlsx'):
    try:
        df = pd.read_csv(csv_file)
        df['Вік'] = df['Дата народження'].apply(calculate_age)
        

        with pd.ExcelWriter(xlsx_file, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='all', index=False)

            categories = {
                'younger_18': df[df['Вік'] < 18],
                '18-45': df[(df['Вік'] >= 18) & (df['Вік'] <= 45)],
                '45-70': df[(df['Вік'] > 45) & (df['Вік'] <= 70)],
                'older_70': df[df['Вік'] > 70]
            }

            for sheet_name, data in categories.items():
                report_cols = data[["ID", "Прізвище", "Ім'я", "По батькові", "Дата народження", "Вік"]]
                report_cols.to_excel(writer, sheet_name=sheet_name, index=False)
        
        print("Ok")

    except FileNotFoundError:
        print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV.")
    except Exception as e:
        print(f"Повідомлення про неможливість створення XLSX файлу. Помилка: {e}")

if __name__ == "__main__":
    create_xlsx_report()