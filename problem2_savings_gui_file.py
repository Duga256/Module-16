"""
Module 16 - Problem 2
Savings Growth Calculator (GUI version, saves results to a file)

The original version of this program asked for input with input() in the
console. This version uses a tkinter window for the input instead. The
calculations are the same: the user enters a starting deposit, a yearly
interest rate and a number of years, and the program shows how the balance
grows each year (interest is compounded once per year).

The results are shown in the window as a table with aligned columns and
2 decimal places, and they are also printed to the console like before.

New in Problem 2: every time the user presses Calculate, the results are
also saved to savings_results.txt (in the same folder as this program).
If the file does not exist yet, it is created. If it already exists, the
new results are added (appended) to the end, so old results are kept.
"""

import os
import tkinter as tk
from datetime import datetime
from tkinter import messagebox

# The results file is kept in the same folder as this program
RESULTS_FILE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "savings_results.txt")


def calculate_growth(initial_deposit, annual_rate_percent, years):
    """Calculate the balance for each year.

    Returns a list of rows. Each row is a tuple:
    (year, start_balance, interest_earned, end_balance)
    """
    growth_rows = []
    balance = initial_deposit
    rate = annual_rate_percent / 100  # turn 5 (%) into 0.05

    for year in range(1, years + 1):
        start_balance = balance
        interest_earned = start_balance * rate
        balance = start_balance + interest_earned
        growth_rows.append((year, start_balance, interest_earned, balance))

    return growth_rows


def format_results_table(initial_deposit, annual_rate_percent, years, growth_rows):
    """Build the results as text: a summary of the inputs, then a table
    with aligned columns and money values rounded to 2 decimal places."""
    header = f"{'Year':>4}  {'Start Balance':>14}  {'Interest':>11}  {'End Balance':>14}"
    divider = "-" * len(header)

    lines = [
        f"Initial deposit:  ${initial_deposit:,.2f}",
        f"Interest rate:    {annual_rate_percent:.2f}% per year",
        f"Number of years:  {years}",
        "",
        header,
        divider,
    ]

    for year, start_balance, interest_earned, end_balance in growth_rows:
        lines.append(
            f"{year:>4}  {start_balance:>14,.2f}  {interest_earned:>11,.2f}  {end_balance:>14,.2f}"
        )

    total_interest = sum(row[2] for row in growth_rows)
    final_balance = growth_rows[-1][3]

    lines.append(divider)
    lines.append(f"Total interest earned:  ${total_interest:,.2f}")
    lines.append(f"Final balance:          ${final_balance:,.2f}")

    return "\n".join(lines)


def save_results_to_file(file_path, results_table):
    """Save one set of results to the results file.

    Mode "a" (append) creates the file if it does not exist, and adds to the
    end of it if it does. Returns True if the file already existed before
    saving, or False if it was just created.
    """
    file_already_existed = os.path.exists(file_path)
    time_stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(file_path, "a", encoding="utf-8") as results_file:
        results_file.write(f"===== Results saved {time_stamp} =====\n")
        results_file.write(results_table + "\n\n")

    return file_already_existed


class SavingsCalculatorApp:
    """The main window: input boxes, buttons and an area for the results."""

    def __init__(self, root):
        """Create all the labels, entry boxes, buttons and the results area."""
        self.root = root
        self.root.title("Savings Growth Calculator")
        self.root.resizable(False, False)

        input_frame = tk.Frame(root, padx=10, pady=10)
        input_frame.pack()

        # Labels and entry boxes for the three inputs
        tk.Label(input_frame, text="Initial deposit ($):").grid(row=0, column=0, sticky="e", pady=3)
        self.deposit_entry = tk.Entry(input_frame, width=15)
        self.deposit_entry.grid(row=0, column=1, pady=3)

        tk.Label(input_frame, text="Yearly interest rate (%):").grid(row=1, column=0, sticky="e", pady=3)
        self.rate_entry = tk.Entry(input_frame, width=15)
        self.rate_entry.grid(row=1, column=1, pady=3)

        tk.Label(input_frame, text="Number of years:").grid(row=2, column=0, sticky="e", pady=3)
        self.years_entry = tk.Entry(input_frame, width=15)
        self.years_entry.grid(row=2, column=1, pady=3)

        # Buttons
        button_frame = tk.Frame(root)
        button_frame.pack()
        tk.Button(button_frame, text="Calculate", width=12,
                  command=self.on_calculate_clicked).pack(side="left", padx=5)
        tk.Button(button_frame, text="Clear", width=12,
                  command=self.on_clear_clicked).pack(side="left", padx=5)

        # Results area. A fixed-width font keeps the table columns lined up.
        self.results_text = tk.Text(root, width=52, height=20, font="TkFixedFont")
        self.results_text.pack(padx=10, pady=(10, 0))

        # Status line that tells the user what happened with the results file
        self.file_status_label = tk.Label(root, text="", fg="dark green", anchor="w")
        self.file_status_label.pack(fill="x", padx=10, pady=(3, 10))

        self.deposit_entry.focus_set()

    def read_inputs(self):
        """Read and check the three entry boxes.

        Returns (initial_deposit, annual_rate_percent, years) if the input is
        valid. Shows an error message and returns None if it is not.
        """
        try:
            initial_deposit = float(self.deposit_entry.get())
            annual_rate_percent = float(self.rate_entry.get())
            years = int(self.years_entry.get())
        except ValueError:
            messagebox.showerror(
                "Invalid input",
                "Please enter numbers only.\nThe number of years must be a whole number.")
            return None

        if initial_deposit <= 0:
            messagebox.showerror("Invalid input", "The initial deposit must be greater than 0.")
            return None
        if annual_rate_percent < 0:
            messagebox.showerror("Invalid input", "The interest rate cannot be negative.")
            return None
        if years < 1 or years > 100:
            messagebox.showerror("Invalid input", "The number of years must be between 1 and 100.")
            return None

        return initial_deposit, annual_rate_percent, years

    def on_calculate_clicked(self):
        """Run when Calculate is pressed: read the input, do the math,
        show the results in the window, print them to the console and
        save them to the results file."""
        inputs = self.read_inputs()
        if inputs is None:
            return

        initial_deposit, annual_rate_percent, years = inputs
        growth_rows = calculate_growth(initial_deposit, annual_rate_percent, years)
        results_table = format_results_table(initial_deposit, annual_rate_percent, years, growth_rows)

        self.results_text.delete("1.0", tk.END)
        self.results_text.insert(tk.END, results_table)
        print(results_table)
        print()

        # Save to the file and tell the user whether it was created or appended
        file_name = os.path.basename(RESULTS_FILE_PATH)
        try:
            file_already_existed = save_results_to_file(RESULTS_FILE_PATH, results_table)
        except OSError as error:
            messagebox.showerror("File error", f"Could not save the results:\n{error}")
            self.file_status_label.config(text="Results were NOT saved.", fg="red")
            return

        if file_already_existed:
            status_message = f"Results appended to existing file {file_name}"
        else:
            status_message = f"New file {file_name} created and results saved"
        self.file_status_label.config(text=status_message, fg="dark green")
        print(status_message)

    def on_clear_clicked(self):
        """Run when Clear is pressed: empty the entry boxes and the results area."""
        self.deposit_entry.delete(0, tk.END)
        self.rate_entry.delete(0, tk.END)
        self.years_entry.delete(0, tk.END)
        self.results_text.delete("1.0", tk.END)
        self.file_status_label.config(text="")
        self.deposit_entry.focus_set()


def main():
    """Create the window and start the program."""
    root = tk.Tk()
    SavingsCalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
