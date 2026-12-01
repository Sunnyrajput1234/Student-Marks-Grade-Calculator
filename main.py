import tkinter as tk
from tkinter import ttk, messagebox
import csv
from pathlib import Path

SUBJECTS = ['Python', 'Mathematics', 'Physics', 'Web Development', 'English']

def calculate(marks):
    if len(marks) != 5 or any(not 0 <= m <= 100 for m in marks):
        raise ValueError('Enter five marks between 0 and 100.')
    total = sum(marks)
    percentage = total / len(marks)
    if any(m < 40 for m in marks):
        grade, status = 'F', 'Fail'
    else:
        status = 'Pass'
        if percentage >= 90: grade = 'A+'
        elif percentage >= 80: grade = 'A'
        elif percentage >= 70: grade = 'B'
        elif percentage >= 60: grade = 'C'
        else: grade = 'D'
    return total, percentage, grade, status

def build_app():
    root = tk.Tk()
    root.title('Student Marks & Grade Calculator')
    root.geometry('720x580')
    root.configure(bg='#edf2f7')
    style = ttk.Style(root)
    style.theme_use('clam')
    style.configure('TButton', padding=8)
    tk.Label(root, text='STUDENT RESULT CALCULATOR', bg='#183153', fg='white', font=('Arial', 20, 'bold'), pady=20).pack(fill='x')
    panel = ttk.Frame(root, padding=22)
    panel.pack(fill='both', expand=True, padx=24, pady=18)
    ttk.Label(panel, text='Student name').grid(row=0, column=0, sticky='w', pady=6)
    name = ttk.Entry(panel, width=32)
    name.grid(row=0, column=1, sticky='ew')
    entries = []
    for i, subject in enumerate(SUBJECTS, 1):
        ttk.Label(panel, text=subject + ' / 100').grid(row=i, column=0, sticky='w', pady=7)
        entry = ttk.Entry(panel)
        entry.grid(row=i, column=1, sticky='ew')
        entries.append(entry)
    panel.columnconfigure(1, weight=1)
    result = tk.StringVar(value='Enter marks to calculate your result.')
    ttk.Label(panel, textvariable=result, font=('Arial', 13, 'bold'), wraplength=570).grid(row=7, column=0, columnspan=2, pady=20)
    def read_result():
        if not name.get().strip(): raise ValueError('Enter student name.')
        return calculate([int(e.get()) for e in entries])
    def show():
        try:
            total, pct, grade, status = read_result()
            result.set(f'Total: {total}/500    Percentage: {pct:.2f}%\nGrade: {grade}    Result: {status}')
        except ValueError as exc:
            result.set('Invalid input: ' + str(exc))
    def save():
        try:
            total, pct, grade, status = read_result()
            path = Path(__file__).with_name('results.csv')
            with path.open('a', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                if f.tell() == 0: writer.writerow(['Name', *SUBJECTS, 'Total', 'Percentage', 'Grade', 'Result'])
                writer.writerow([name.get().strip(), *[int(e.get()) for e in entries], total, pct, grade, status])
            show()
            messagebox.showinfo('Saved', 'Result saved to results.csv')
        except (ValueError, OSError) as exc: result.set(str(exc))
    def reset():
        for entry in [name, *entries]: entry.delete(0, 'end')
        result.set('Enter marks to calculate your result.')
    buttons = ttk.Frame(panel)
    buttons.grid(row=6, column=0, columnspan=2, pady=12)
    for label, command in [('Calculate', show), ('Save CSV', save), ('Reset', reset)]:
        ttk.Button(buttons, text=label, command=command).pack(side='left', padx=5)
    return root, name, entries, show, result

if __name__ == '__main__':
    build_app()[0].mainloop()
