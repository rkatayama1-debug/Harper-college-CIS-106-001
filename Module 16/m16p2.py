
import tkinter as tk


# Calculates the employee bonus and saves the results
def calculateBonus():
    name = nameEntry.get()
    salary = float(salaryEntry.get())
    rate = float(rateEntry.get())

    bonus = salary * rate

    result = 'Employee: ' + name
    result = result + '\nSalary: $' + '{:,.2f}'.format(salary)
    result = result + '\nBonus: $' + '{:,.2f}'.format(bonus)

    # Displays the results in the window
    resultLabel.config(text=result)

    # Saves the results to a file
    file = open('bonus_results.txt', 'a')
    file.write(result + '\n\n')
    file.close()

    resultLabel.config(text=result + '\n\nResults saved to file.')


# Creates the main window
window = tk.Tk()
window.title('Employee Bonus Calculator')
window.geometry('350x320')

# Employee name
tk.Label(window, text='Employee Name:').pack()
nameEntry = tk.Entry(window)
nameEntry.pack()

# Employee salary
tk.Label(window, text='Employee Salary:').pack()
salaryEntry = tk.Entry(window)
salaryEntry.pack()

# Bonus rate
tk.Label(window, text='Bonus Rate (example 0.10):').pack()
rateEntry = tk.Entry(window)
rateEntry.pack()

# Calculate button
calculateButton = tk.Button(
    window,
    text='Calculate and Save',
    command=calculateBonus
)
calculateButton.pack(pady=10)

# Displays the results
resultLabel = tk.Label(window, text='', justify='left')
resultLabel.pack()

window.mainloop()
