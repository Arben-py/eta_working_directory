    #-Helper script for small universal functions all around the program to make each script cleaner
    #-Developed by:Arben Bajrami.


"""
GUI events function will be written in the helper module.
In this script will be a section dedicated just for these functions 
to make the code more understandable

"""


from datetime import datetime
from tkinter import TclError
import functools
import logging 
from datetime import time
import sys 
import os
import tkinter.font as tkFont
from tkinter import messagebox
from ctypes import windll
from tkinter import ttk
from typing import Optional
from pathlib import Path


def format_week_range(start_str, end_str):
    """
    Date formatter helper function for weekly diagram chart.
    """
    if start_str and end_str :
        start_date = datetime.strptime(start_str, "%Y-%m-%d")
        end_date = datetime.strptime(end_str, "%Y-%m-%d")

        s_lbl = start_date.strftime("%b %d").replace(" 0", " ")
        e_lbl = end_date.strftime("%b %d").replace(" 0", " ")

        return f"{s_lbl} – {e_lbl}: "
   

def safe_execute(func):
    """
    Excecution decorator to catch runtime errors and close the application safely when 
    a bug accours.
    """
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except TclError as tcl_error:
            print(f"TCL Error occurred in function {func.__name__}: ")
            return None  
        except Exception as e:
            print(f"Runtime Error occurred in function {func.__name__}: {e}")
           
            return None 
    return wrapper




def glitch_detector(threshold_seconds=0.1, max_calls_per_second=10):
    """
    Glitch decorator to log the time a function needs to be excecuted.
    This decorator is for test purposes ONLY!
    """
    call_times = []

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal call_times
            now = time.time()
            call_times = [t for t in call_times if now - t < 1]  # keep only recent calls
            call_times.append(now)

            # Detect rapid repeated calls
            if len(call_times) > max_calls_per_second:
                logging.warning(f"⚠️ Glitch suspected: {func.__name__} called {len(call_times)} times in 1s")

            # Detect slow execution
            start = time.perf_counter()
            result = func(*args, **kwargs)
            elapsed = time.perf_counter() - start
            if elapsed > threshold_seconds:
                logging.warning(f"🐢 Slow widget update in {func.__name__}: {elapsed:.3f}s")

            return result
        return wrapper
    return decorator

def resource_path(relative_path: str) -> str:
    """
    Get absolute path to resource, works for dev and for compiled apps.
    """
    if getattr(sys, "frozen", False):
        BASE_DIR = Path(sys.executable).resolve().parent

    else:
        BASE_DIR = Path(__file__).resolve().parents[1]

    return str(BASE_DIR / relative_path)


def get_physical_resolution() -> int:
    """
    Function to get the physical resolution of the current working monitor.
    """
    user32 = windll.user32
    user32.SetProcessDPIAware()
    width = user32.GetSystemMetrics(0)
    height = user32.GetSystemMetrics(1)
    
    return width, height


#--Section with the Helper Functions of the GUI events in the whole Application.
#--To any future developer who might have to touch this file.
#       -Please be very carefull of what you touch and delete from this file.
#       -IF THERE IS NEEDED TO CHANGE SOMETHING FROM THIS FILE CALL ITS TRUE DEVELOPER!!!



class LoadingSimulator:
    """
    Manager class for dots simulator . .. ...
    """
    def __init__(self,running:bool,widget:any,milliseconds:int|float,text=Optional[str]) -> None:

        # Define class parameters
        self.running = running
        self.widget = widget
        self.dots = 0
        self.milliseconds = milliseconds
        self.after_id = None
        self.text = text
        
    def enable_loading(self):
        """
        Function to start the simulation
        """

        if self.running:
            return 
        
        self.running = True
        self.loading_simulation()

    def loading_simulation(self):
        """
        Function to proceed with the dots simulation 
        and their calculation
        """
        if not self.running:
            return 
        
        self.dots = (self.dots+1) % 4

        self.widget.configure(
            text=f"Loading{"."*self.dots}"
        )

        self.after_id = self.widget.after(
        self.milliseconds, self.loading_simulation
        )

    def stop(self):
        """
        Function to stop the simulation
        """
        self.running = False

        if self.after_id is not None:
            self.widget.after_cancel(self.after_id)
            self.after_id = None



def focus_out_treeview(event,treeview,Columns):
    """
    Function to resize a treeview heading and columns on focus out event.
    """
    for col in Columns:
        width = 130 if col == "Description" else 120 
        treeview.heading(col, text=col,anchor="center")
        treeview.column(col,anchor="center",width=width)


def release_focus(event,__widget__):
    """
    Function to shift the focus from one widget to another.

    event widget = the widget wich has a bind command.
    __widget__ = the widget that has focus
    """
    if event.widget != __widget__:  
        event.widget.focus_set()


def adjust_column_width_treeview(col_name,treeview,Columns,font_family,font_size):
    """
    Function to adjust the columns of a treeview widgets to the text size of their cells 
    while the interface is still running...
    """

    # Define attributes for text and cell 
    font = tkFont.Font(family=font_family, size=font_size)
    column_width = treeview.column(col_name, "width")
    max_width = font.measure(col_name)
    column_index = Columns.index(col_name)


    for row_id in treeview.get_children():
        # Finds cell value
        values = treeview.item(row_id, "values")
        cell_value = values[column_index]

        # Calculates max width
        text_width = font.measure(str(cell_value))
        max_width = max(max_width, text_width) + font_size

        # Updates treeview
        treeview.column(col_name,width=max_width)

    if column_width < max_width:
        treeview.column(col_name, width=max_width)  

    

def focus_in_button(e,button,img):
    """
    Function to change the image of a button when mouse is hovering in the button specified.
    """
    button.configure(image=img)

def focus_out_button(e,button,img):
    """
    Function to change the image of a button when mouse is hovering out of the button specified.
    """
    button.configure(image=img)
    
def focus_in_textbox(event,textbox,placeholder):
    """
    Function to delete the placeholder text when mouse is focused inside this textbox.
    """
    if textbox.get("1.0", "end-1c") == placeholder:  
        textbox.delete("1.0", "end")  

def focus_out_textbox(event,textbox,placeholder):
    """
    Function to write the placeholder text when mouse is not focused inside this textbox.
    """
    if textbox.get("1.0", "end-1c").strip() == "":  
        textbox.insert("1.0", placeholder)

def toggle_password_entries(main_entry=None,sub_entry=None,checkbox=any) -> None:
    """
    Function to toggle password visibility in different interfaces.
    usually there is password and confirm password entries.
    wich means:
                main entry = first password entry 
                sub entry = secondary password entry.
    """

    # Checks if there is 2 entry points and proceeds updating in the right order.
    if main_entry and sub_entry:
        if main_entry.cget("show") == "":

            main_entry.configure(show="*")
            sub_entry.configure(show="*")
            checkbox.configure(text="Show Password")

        else:

            main_entry.configure(show="")
            sub_entry.configure(show="")
            checkbox.configure(text="Hide Password")

    # In cases there is only one password entry it toggles only the visibility of one 
    # entry point
    elif sub_entry is None:
        if main_entry.cget("show") == "":
            main_entry.configure(show="*")
        else:
            main_entry.configure(show="")


def toggle_checkbox_yes(checkbox_yes_var,checkbox_no_var):
    """
    Function to toggle the values of a checkbox variable 
    only one checkbox can be selected at a time.
        so if checkbox yes is selected the value of checkbox no will be setted automaticly to 0
    """
    if checkbox_yes_var.get() == 1:
        checkbox_no_var.set(0)

def toggle_checkbox_no(checkbox_yes_var,checkbox_no_var):
    """
    Function to toggle the values of a checkbox variable 
    only one checkbox can be selected at a time.
        so if checkbox no is selected the value of checkbox yes will be setted automaticly to 0
    """
    if checkbox_no_var.get() == 1:
        checkbox_yes_var.set(0)
    
def handle_arrow_key_event(event,next_widget):
    """
    Manages the arrows up and down events.
    When user presses the up arrow the focus will shift to the next widget.
    """
    if event.keysym == "Down":
        next_widget.focus_set()  
    elif event.keysym == "Up":
        next_widget.focus_set() 

def update_theme_based_on_selected_row(event,style,treeview,current_interface):
    """
    Function to check the expense status and update the ui of this selected row
    based on status and current interface.
    """

    #--Update this function with a for loop...
    
    # Defines what user has selected
    row_selected = treeview.selection()  

    # No row is selected just return...
    if not row_selected:
        return  

    # First row that user has selected.
    # Incase there are multiple rows selected they are compared with their
    # status from the first row.
    first_row_id = row_selected[0]
    first_row_status = treeview.item(first_row_id, "values")[-2]

    # Lists of the statuses seperated into 2 groups
    group_pending = ["Pending"]
    group_non_pending = ["Approved", "Approved \nHidden", "Declined", "Hidden"]

    # Empty lists wich seperated valid and invalid selections
    valid_selection = []  
    invalid_selection = [] 

    # Iterates throught the selected rows in order to seperate them based on status
    for row_id in row_selected:
        _values = treeview.item(row_id,"values")
        row_status = _values[-2]

        if first_row_status in group_pending:
            if row_status in group_pending:
                valid_selection.append(row_id)
            else:
                invalid_selection.append(row_id)

        elif first_row_status in group_non_pending:
            if row_status in group_non_pending:
                valid_selection.append(row_id)
            else:
                invalid_selection.append(row_id)

    # Updates the treeview to not show the invalid rows selected
    treeview.selection_remove(invalid_selection)

    if current_interface == "Expense History":
        if first_row_status == "Pending":
            style.map("Expenses.Treeview",
                    background=[("selected", "gray")], 
                    foreground=[("selected", "black")])
        else:
            style.map("Expenses.Treeview",
                    background=[("selected", "#89CFF0")], 
                    foreground=[("selected", "white")])


    elif current_interface == "Approvals":
        if first_row_status == "Pending":
            style.map("Approvals.Treeview",
                    background=[("selected", "#89CFF0")], 
                    foreground=[("selected", "white")])
        else:
            style.map("Approvals.Treeview",
                    background=[("selected", "gray")], 
                    foreground=[("selected", "black")])
            

def update_text_based_on_status(event,treeview):

    """
    Function to update the text of each row based on their status. 
    I use unicode symbols to enhance the ui a little by showing something similiar to icons.
    """
    expense_rows = treeview.get_children()

    treeview.tag_configure("pending_tag", background="lightgray", foreground="black")

    """--At the moment these tags remain empty untill the next version were i can thing of something cool 
        to add inside these tags --
    """
        #expense_treeview.tag_configure("approved_tag", )     
        #expense_treeview.tag_configure("declined_tag", )  
        #expense_treeview.tag_configure("approved_hidden_tag",) 
        #expense_treeview.tag_configure("hidden_tag", )  


    for row_id in expense_rows:
        treeview_data = list(treeview.item(row_id)["values"])
        expense_status = treeview_data[6]
            
        if expense_status == "Pending":
            expense_status = "⏳ Pending"
            tag = "pending_tag"
            treeview_data[6] = expense_status
            
        elif expense_status == "Approved":
            expense_status = "✅ Approved"
            tag = "approved_tag"
            treeview_data[6] = expense_status

        elif expense_status == "Declined":
            expense_status = "❌ Declined"
            tag = "declined_tag"
            treeview_data[6] = expense_status
            
        elif expense_status == "Approved \nHidden":
            expense_status = "✅ Approved 🔒"
            tag = "approved_hidden_tag"
            treeview_data[6] = expense_status

        elif expense_status == "Hidden":
            expense_status = "🔒"
            tag = "hidden_tag"
            treeview_data[6] = expense_status

        if tag is not None:
           treeview.item(row_id, values=treeview_data, tags=(tag,)) 


def check_selection_based_on_interface(event,interface:str,treeview:ttk.Treeview):
    """
    Function to check the row selection of the expense selected by the user
    for opening the dialog window so the user can overview the expense with details...
    """

    if interface == "Expense History":
        selected_expense = treeview.selection()  

        if not treeview.get_children():
            messagebox.showerror("Error", "There isn't any expense to view!")
            return 
    
        if not selected_expense:
            messagebox.showerror("Error", "Please select an Expense!")
            return
        
        expense_status = treeview.item(selected_expense[0])["values"][6]

        if expense_status == "Pending":
            messagebox.showerror("Error","This expense is still pending for Status Change!")
            return

        if len(selected_expense) == 1:
            _expense_id = treeview.item(selected_expense[0])["values"][7]
            return [True,_expense_id] # Calls dialog window
            
        else:
            messagebox.showerror("Error", "Please select only one Expense at a time!")

    elif interface == "Approvals":

        selected_expense = treeview.selection()  
    
        if not treeview.get_children():
            messagebox.showerror("Error", "There isn't any expense that needs Approval!")
            return 
    
        if not selected_expense:
            messagebox.showerror("Error", "Please select an Expense!")
            return
        
        expense_status = treeview.item(selected_expense[0])["values"][5]

        if expense_status == "Approved":
            messagebox.showinfo("Info.", "This expense has already been Approved!")
            return
        
        elif expense_status == "Declined":
            messagebox.showinfo("Info","This expense has already been Declined!")
            return
        elif expense_status == "Approved \nHidden":
            messagebox.showinfo("Info","This expense has already been proccessed")
            return

        
        if len(selected_expense) == 1:
            expense_id = treeview.item(selected_expense[0])["values"][6]
            return [True,expense_id,selected_expense]

        else:
            messagebox.showerror("Error", "Please select only one Expense at a time!") 


def feature_not_implemented(event=None):
    """ 
    This function will be used only when the developers of this 
    software need to show a message where they notify the user that a certain
    feture is not implemented yet.
    """
    messagebox.showinfo("Expense Tracker Information","""
**Hello, User!**

This message has been generated by the developers of this application.

The feature you are trying to access has not yet been implemented in the current version of the software.

We apologize for any inconvenience and appreciate your understanding and continued use of our application.

**Best regards,**  
**THE DEVELOPERS**
""")