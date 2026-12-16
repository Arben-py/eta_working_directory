import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog, messagebox
from tksheet import Sheet
import sqlite3

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class SQLiteAdmin(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("SQLite Admin Tool")
        self.geometry("1200x700")  # Bigger window

        # Button to browse database
        self.select_button = ctk.CTkButton(self, text="Select Database", command=self.select_db, height=40, width=200, font=("Arial", 14))
        self.select_button.pack(pady=10)

        # Notebook for tables
        self.notebook = tk.ttk.Notebook(self)
        self.notebook.pack(expand=True, fill="both", padx=15, pady=15)

        self.conn = None
        self.cursor = None

    def select_db(self):
        db_path = filedialog.askopenfilename(
            title="Select SQLite Database",
            filetypes=[("SQLite Database", "*.db")]
        )
        if not db_path:
            return

        # Connect to the database
        try:
            if self.conn:
                self.conn.close()
            self.conn = sqlite3.connect(db_path)
            self.cursor = self.conn.cursor()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open database: {e}")
            return

        # Clear previous tabs
        for tab in self.notebook.winfo_children():
            tab.destroy()

        # Load tables
        self.cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [row[0] for row in self.cursor.fetchall()]

        if not tables:
            messagebox.showinfo("Info", "No tables found in database.")
            return

        for table in tables:
            self.add_table_tab(table)

    def add_table_tab(self, table_name):
        frame = tk.Frame(self.notebook, padx=10, pady=10)
        self.notebook.add(frame, text=table_name)

        # Get columns
        self.cursor.execute(f"PRAGMA table_info({table_name});")
        columns = [row[1] for row in self.cursor.fetchall()]

        # Get all rows
        self.cursor.execute(f"SELECT * FROM {table_name}")
        rows = self.cursor.fetchall()

        # Create tksheet
        sheet = Sheet(
            frame,
            data=rows,
            headers=columns,
            height=500  # bigger sheet
        )
        sheet.pack(expand=True, fill="both")

        # Make rows and columns bigger
        sheet.set_row_heights(35)
        sheet.set_column_widths(500)

        # Increase fonts for readability
        sheet.set_options(
            header_font=("Arial", 25,"underline"),
            data_font=("Arial", 20)
        )
        sheet.redraw()

        # Enable editing
        sheet.enable_bindings((
            "single_select",
            "row_select",
            "column_select",
            "arrowkeys",
            "right_click_popup_menu",
            "copy",
            "cut",
            "paste",
            "delete",
            "edit_cell"
        ))

        # Save button
        save_button = ctk.CTkButton(frame, text="Save Changes", command=lambda s=sheet, t=table_name: self.save_table(s, t), height=35, width=150, font=("Arial", 12))
        save_button.pack(pady=10)

    def save_table(self, sheet: Sheet, table_name: str):
        try:
            data = sheet.get_sheet_data()
            # Get primary key column for update (assume first column is PK)
            self.cursor.execute(f"PRAGMA table_info({table_name});")
            columns_info = self.cursor.fetchall()
            pk_col = None
            for col in columns_info:
                if col[5] == 1:  # PK
                    pk_col = col[1]
                    break

            if not pk_col:
                messagebox.showwarning("Warning", f"No primary key found in {table_name}. Save skipped.")
                return

            for row in data:
                pk_value = row[0]  # assume PK is first column
                set_values = ", ".join([f"{col} = ?" for col in columns_info[1:]])
                update_values = row[1:] + [pk_value]
                sql = f"UPDATE {table_name} SET {set_values} WHERE {pk_col} = ?"
                self.cursor.execute(sql, update_values)

            self.conn.commit()
            messagebox.showinfo("Success", f"Table '{table_name}' saved successfully.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save table: {e}")

if __name__ == "__main__":
    app = SQLiteAdmin()
    app.mainloop()