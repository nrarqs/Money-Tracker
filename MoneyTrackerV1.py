import sqlite3
from datetime import datetime
from fpdf import FPDF
import os
import platform

def init_database():
    con = sqlite3.connect("expenses.db")
    cursor = con.cursor()
    cursor.execute('''
                CREATE TABLE IF NOT EXISTS transactions(
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        date TEXT,
                        product TEXT,
                        price REAL,
                        category TEXT
                )
    ''')
    con.commit()
    con.close()

def add():
    con = sqlite3.connect("expenses.db")
    cursor = con.cursor()
    print("\n--- Add a new thing ---")
    product = input("What you've bought today?\n")
    price = input("How much it cost?\n")
    category = input("From which category comes from?\n")
    date_now = datetime.now().strftime("%Y-%m-%d")

    sql_command = '''
        INSERT INTO transactions (date, product, price, category)
        VALUES (?, ?, ?, ?)
    '''
    cursor.execute(sql_command, (date_now, product, price, category))
    con.commit()
    con.close()
    print(f"Succes! You've added '{product}' in value of {price} RON.")

def view_all():
    con = sqlite3.connect("expenses.db")
    cursor = con.cursor()
    cursor.execute("SELECT * FROM transactions")
  
    rows = cursor.fetchall() 

    print(f"\n{'id':<5} | {'date':<12} | {'product':<15} | {'price':<10}")
    print("-" * 50)
    
    for r in rows:
        print(f"{r[0]:<5} | {r[1]:<12} | {r[2]:<15} | {r[3]:<10}")
    con.close()

def delete_expense():
    view_all()
    target_id = input("\nInsert the ID you want to delete: ")

    con = sqlite3.connect("expenses.db")
    cursor = con.cursor()

    cursor.execute("DELETE FROM transactions WHERE id = ?", (target_id,))
    con.commit()
    con.close()
    print(f"Transaction with ID {target_id} has been deleted.")

def generate_pdf():
    con = sqlite3.connect("expenses.db")
    cursor = con.cursor()
    date_now = datetime.now().strftime("%Y-%m-%d")
    
    cursor.execute("SELECT product, category, price FROM transactions WHERE date = ?", (date_now,))
    items = cursor.fetchall()
    
    cursor.execute("SELECT SUM(price) FROM transactions WHERE date = ?", (date_now,))
    total_value = cursor.fetchone()[0] or 0
    con.close()

    if not items:
        print("\nNo transactions for today!")
        return

    pdf = FPDF()
    pdf.add_page()
    
    pdf.set_fill_color(44, 62, 80)
    pdf.rect(0, 0, 210, 40, 'F')
    
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 24)
    pdf.cell(0, 20, "DAILY EXPENSE REPORT", ln=True, align='C')
    
    pdf.set_font("Helvetica", size=10)
    pdf.cell(0, 5, f"Date: {date_now} | MoneyTracker v1.0", ln=True, align='C')
    pdf.ln(20)

    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_fill_color(230, 230, 230) 
    
    pdf.cell(80, 12, " Product", border='B', fill=True)
    pdf.cell(60, 12, " Category", border='B', fill=True)
    pdf.cell(50, 12, " Price ", border='B', ln=True, fill=True, align='R')

    pdf.set_font("Helvetica", size=11)
    fill = False
    for p, c, pr in items:
        pdf.set_fill_color(248, 248, 248)
        pdf.cell(80, 10, f" {p}", border='B', fill=fill)
        pdf.cell(60, 10, f" {c}", border='B', fill=fill)
        pdf.cell(50, 10, f"{pr:.2f} RON ", border='B', ln=True, fill=fill, align='R')
        fill = not fill

    pdf.ln(10)
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(44, 62, 80)
    pdf.cell(140, 10, "TOTAL:", align='R')
    pdf.set_draw_color(44, 62, 80)
    pdf.set_line_width(0.5)
    pdf.cell(50, 10, f" {total_value:.2f} RON ", border='B', ln=True, align='R')

    pdf.set_y(-30)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(150, 150, 150)
    pdf.cell(0, 10, "Generated automatically via Python CLI Tool", align='C')

    file_name = f"Report_{date_now}.pdf"
    pdf.output(file_name)

    system = platform.system()
    if system == "Darwin":
        os.system(f"open {file_name}")
    elif system == "Windows":
        os.startfile(file_name)
    elif system == "Linux":
        os.system(f"xdg-open {file_name}")


def main_menu():
    init_database()

    while True:
        print("\n--- Money Tracker ---")
        print("1. Add expense")
        print("2. View All")
        print("3. Delete Expense")
        print("4. Show Total")
        print("5. Export Today as PDF")
        print("6. Exit")
        choice = input("\nSelect an option: ")

        if choice == "1":
            add()
        elif choice == "2":
            view_all()
        elif choice == "3":
            delete_expense()
        elif choice == "4":
            total()
        elif choice == "5":
            generate_pdf()
        elif choice == "6":
            print("\nGoodbye!")
            break 
        else:
            print("Invalid option. Try again!")

def total():
    con = sqlite3.connect("expenses.db")
    cursor = con.cursor()
    cursor.execute("SELECT SUM(price) FROM transactions WHERE date = date('now')")

    result = cursor.fetchone()
    total = result[0]

    con.close()

    if total is None:
        return 0
    

    print(f"\nTotal for today is {total} RON")

main_menu()