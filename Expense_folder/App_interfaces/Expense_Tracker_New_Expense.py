    #-Module to create New Expense interface in Expense Tracker Application.
    #-Developed by:Arben Bajrami

import customtkinter as ctk 
from PIL import Image 
from Utilities.ETA_helpers import resource_path,toggle_checkbox_no,toggle_checkbox_yes,handle_arrow_key_event,focus_in_button,focus_out_button,focus_in_textbox,focus_out_textbox
from __widgets__._tooltip_ import CTkToolTip
from __widgets__._ctkdatepicker_ import CtkDatePicker
import time
from tkinter import messagebox
from Utilities.constants import  EXPENSE_REQUESTED_SUCCESFULLY , HIDDEN_EXPENSE_REQUESTED_SUCCESFULLY
from tkinter import ttk

"""
There is still an update to be done here about the `save draft ` command.
This update will be in pending state at the moment so i can finish the refactor of this program.
I will think of a new system to handle multiple drafts at a time.
"""

ctk.deactivate_automatic_dpi_awareness = True

class ExpenseTrackerNewExpense: 
    """
    class to create and manage New Expense interface. 
    """
    def __init__(self,parent_window,parent_frame,scaler,backend,previous_interface,called_from_object,_ttk_style,icon_manager) -> None:

        # Defining class parameters...
        self.parent_window = parent_window 
        self.parent_frame = parent_frame
        self.scaler = scaler
        self.backend = backend
        self.current_interface = "New Expense"
        self.previous_interface = previous_interface
        self.called_from_object = called_from_object
        self.checkbox_yes_var = ctk.IntVar()
        self.checkbox_no_var = ctk.IntVar()
        self._ttk_style = _ttk_style

        self.icon_manager = icon_manager

        # In some cases depending from wich object it is being called
        # i have to check if this data is None so i can create a new class 
        # of ttk.Style()
        if self._ttk_style == None:
            self._ttk_style = ttk.Style()
        
        
    def initialise_new_expense(self):
        """
        Function to create the new expense interface structure. 
        """

        # Optimize the master window for new expense and change the working interface variable
        self.parent_window.title("Expense Tracker App | New Expense")
        self.parent_frame.configure(fg_color="#6F8FAF")
        self._ttk_style.theme_use("clam")

        for widgets in self.parent_frame.winfo_children():
            widgets.pack_forget()
        self.parent_frame.update_idletasks()

        self.load_masters_new_expense()

    def load_masters_new_expense(self):
        """
        Function to create all the master frames in New Expense.
        Creates the masters in a respectfull order.
        """

        # A sub-parent frame wich serves as the header of the New Expense interface 
        container_frame = ctk.CTkFrame(
            self.parent_frame,
            fg_color="#6F8FAF",
            height=self.scaler.scale_h(70),
        )    
        container_frame.pack(side='top', fill="x")
        container_frame.pack_propagate(False)

        # Child widget. Needs to be created and packed before the invoice container beacuse
        # of packing bugs.  (GUI problem)
        canvas_line = ctk.CTkCanvas(
            self.parent_frame,
            height=2,
            bg='white',
            bd=0,
            highlightthickness=0
        )
        canvas_line.pack(fill="x", pady=(self.scaler.scale_pady(8), 0), padx=self.scaler.scale_padx(25))

        # A sub-parent frame wich holds 2 widgets --> Invoice Frame(master) , Save button(child)
        invoice_container  = ctk.CTkFrame(
            self.parent_frame,
            fg_color="#6F8FAF",
            width=self.scaler.scale_w(477),
            height=self.scaler.scale_h(728),
            corner_radius=10
        )
        invoice_container.pack(side='right',anchor='ne',padx=(0,self.scaler.scale_padx(20)),pady=(self.scaler.scale_pady(48),0))
        invoice_container.pack_propagate(False)

        invoice_frame = ctk.CTkFrame(
            invoice_container,
            fg_color="#4682B4",
            width=self.scaler.scale_w(477),
            height=self.scaler.scale_h(551),
            corner_radius=10
        )
        invoice_frame.pack()
        invoice_frame.pack_propagate(False)

        #-----------------------#

        # Second Parent frame for the left side of the interface..
        second_parent_frame = ctk.CTkFrame(
            self.parent_frame,
            fg_color="#6F8FAF",
            height=self.scaler.scale_h(550),
            corner_radius=0
        )
        second_parent_frame.pack(anchor="w",padx=self.scaler.scale_padx(30),pady=(self.scaler.scale_pady(50),0),fill='x')
        second_parent_frame.pack_propagate(False)

        # A sub-parent frame to hold the left side widgets of the Second Parent Frame(second_parent_frame). 
        left_side_container = ctk.CTkFrame(
            second_parent_frame,
            fg_color="#6F8FAF",
            corner_radius=0,
            width=self.scaler.scale_w(250)
        )
        left_side_container.pack(side='left',fill='y')
        left_side_container.pack_propagate(False)

        self.load_children_new_expense(container_frame,second_parent_frame,left_side_container,invoice_container,invoice_frame)

    def load_children_new_expense(self,header_container,second_parent_frame,left_side_container,invoice_container,invoice_frame):
        """
        Function to create and pack all the children in homepage masters.
        """

        # Creates and caches the icons of the exit button.
        _normal_exit_icon = self.icon_manager.get_image("Main App","Normal_exit_icon") 
        _normal_exit_icon.configure(size=(self.scaler.scale_w(50),self.scaler.scale_h(50)))

        _on_hover_exit_icon = self.icon_manager.get_image("Main App","On_hover_exit_icon")
        _on_hover_exit_icon.configure(size=(self.scaler.scale_w(50),self.scaler.scale_h(50)))


        # At the top of this function i have packed the "heavy widgets" for performance and painting lag problems with python.
        # I found a way to work around the limits of python purely by logic and algorithm.
        placeholder_text = "Enter Description"

        subject_entry = ctk.CTkEntry(
            second_parent_frame,
            placeholder_text="Enter Subject",
            placeholder_text_color="white",
            width=self.scaler.scale_w(560),
            corner_radius=8,
            font=("Garamond",self.scaler.scale_font(25)),
            text_color='#FFE5B4',
            fg_color='#87CEFA'
        )
        subject_entry.pack(anchor='ne',pady=(self.scaler.scale_pady(13),0))    
        subject_entry.bind("<Down>",lambda e:handle_arrow_key_event(e,merchant_entry))
        subject_entry.bind("<Up>",lambda e:handle_arrow_key_event(e,description_entry))

        merchant_entry = ctk.CTkEntry(
            second_parent_frame,
            placeholder_text="Enter Merchant",
            placeholder_text_color="white",
            width=self.scaler.scale_w(560),
            corner_radius=8,
            font=("Garamond",self.scaler.scale_font(25)),
            text_color='#FFE5B4',
            fg_color='#87CEFA'
        )
        merchant_entry.pack(anchor='ne',pady=(self.scaler.scale_pady(37),0))
        merchant_entry.bind("<Down>",lambda e:handle_arrow_key_event(e,date_entry))
        merchant_entry.bind("<Up>",lambda e:handle_arrow_key_event(e,subject_entry))

        date_entry = CtkDatePicker(
           second_parent_frame,
           font=("Garamond", self.scaler.scale_font(25)),
            text_color='white',
            fg_color='#87CEFA', 
            corner_radius=8,
            state='readonly',
            width=self.scaler.scale_w(560),
        )
        date_entry.pack(anchor='ne',pady=(self.scaler.scale_pady(37),0))
        date_entry.bind("<Down>",lambda e:handle_arrow_key_event(e,amount_entry))
        date_entry.bind("<Up>",lambda e:handle_arrow_key_event(e,merchant_entry))
        

        _container_  = ctk.CTkFrame(
            second_parent_frame,
            fg_color="#6F8FAF",
            height=self.scaler.scale_h(30)
        )
        _container_.pack(fill='x',anchor='n',pady=(self.scaler.scale_pady(37),0))
        _container_.pack_propagate(False)


        amount_entry = ctk.CTkEntry(
            _container_,
            placeholder_text="Enter Amount",
            placeholder_text_color="white",
            width=self.scaler.scale_w(320),
            corner_radius=8,
            font=("Garamond",self.scaler.scale_font(25)),
            text_color='#FFE5B4',
            fg_color='#87CEFA'
        )
        amount_entry.pack(side='left')
        amount_entry.bind("<Down>",lambda e:handle_arrow_key_event(e,description_entry))
        amount_entry.bind("<Up>",lambda e:handle_arrow_key_event(e,date_entry))
        

        currency_menu = ctk.CTkComboBox(
            _container_,
            font=("Garamond", self.scaler.scale_font(25)),
            text_color='white',
            values=["USD", "EUR", "AL"], 
            fg_color='#87CEFA', 
            dropdown_fg_color='#87CEFA',
            corner_radius=8,
            state='readonly' 
        )
        currency_menu.pack(side='right')
        currency_menu.set("Currency") 

        category_menu = ctk.CTkComboBox(
            second_parent_frame,
            font=("Garamond", self.scaler.scale_font(25)),
            text_color='white',
            values=["Food & Dining","Transportation","Housing","Entertainment","Healthcare","Other"],  
            fg_color='#87CEFA', 
            dropdown_fg_color='#87CEFA',
            corner_radius=8,
            state='readonly',
            width=self.scaler.scale_w(560),
            command=lambda e:self.handle_category_selection(e,category_menu)
        )
        category_menu.pack(anchor='ne',pady=(self.scaler.scale_pady(66),0))
        category_menu.set("Type")
        

        description_entry = ctk.CTkTextbox(
            second_parent_frame,
            width=self.scaler.scale_w(560),
            height=self.scaler.scale_h(108),
            corner_radius=8,
            font=("Garamond",self.scaler.scale_font(25)),
            text_color='#FFE5B4',
            fg_color='#87CEFA',
            wrap="word" 
        )
        description_entry.pack(anchor='ne',pady=(self.scaler.scale_pady(37),0))
        description_entry.insert("1.0",placeholder_text)
        description_entry.bind("<Down>",lambda e:handle_arrow_key_event(e,subject_entry))
        description_entry.bind("<Up>",lambda e:handle_arrow_key_event(e,amount_entry))
        description_entry.bind("<FocusIn>",lambda e: focus_in_textbox(e,description_entry,placeholder_text))
        description_entry.bind("<FocusOut>",lambda e: focus_out_textbox(e,description_entry,placeholder_text))

        #-----------------------------------------------------#

        for widgets in second_parent_frame.winfo_children():
            widgets.update_idletasks()
            widgets.update()


        # Children of the header sub-parent frame
        interface_title = ctk.CTkLabel(
            header_container,
            text="New expense",
            font=("Garamond", self.scaler.scale_font(55)),
            text_color="white"
        )
        interface_title.pack(side='left', padx=self.scaler.scale_padx(30), pady=(self.scaler.scale_pady(10), 0))

        exit_button = ctk.CTkButton(
            header_container,
            image=_normal_exit_icon,
            text="",
            fg_color='transparent',
            hover_color="#6F8FAF",
            command=lambda:self.exit_new_expense_interface(),
            width=self.scaler.scale_w(50),
            height=self.scaler.scale_h(50),
            corner_radius=10,
            cursor="hand2",
        
        )
        exit_button.pack(side='right', pady=(self.scaler.scale_pady(5), 0), padx=self.scaler.scale_padx(30))
        CTkToolTip(exit_button,message="Exit",text_size=self.scaler.scale_font(15))
        exit_button.bind("<Enter>",lambda e:focus_in_button(e,exit_button,_on_hover_exit_icon))
        exit_button.bind("<Leave>",lambda e:focus_out_button(e,exit_button,_normal_exit_icon))

        #--------------------------------------#

        # Children of invoice frame.
        invoice_button = ctk.CTkButton(
            invoice_frame,
            text="✢",
            font=("Garamond", self.scaler.scale_font(25)),
            text_color='white',
            width=10,
            cursor="hand2"
        )
        invoice_button.pack(side='top', pady=(self.scaler.scale_pady(230),0))

        invoice_label = ctk.CTkLabel(
            invoice_frame,
            text="Upload Invoice",
            font=("Garamond", self.scaler.scale_font(30)),
            text_color='white'
        )
        invoice_label.pack(side='top', ) 

        #-------------------------#

        # Children in the left side of the interface type == ctk.CTkLabel()
        subject_label = ctk.CTkLabel(
            left_side_container,
            text="Subject:",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        subject_label.pack(anchor="nw",pady=(self.scaler.scale_pady(13),0))

        merchant_label = ctk.CTkLabel(
            left_side_container,
            text="Merchant:",
            font=("GAramond",self.scaler.scale_font(30)),
            text_color="white"
        )
        merchant_label.pack(side="top",anchor="nw",pady=(self.scaler.scale_pady(37),0))

        date_label = ctk.CTkLabel(
            left_side_container,
            text="Date:",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color="white"
        )
        date_label.pack(side="top",anchor="nw",pady=(self.scaler.scale_pady(38),0))

        total_label = ctk.CTkLabel(
            left_side_container,
            text="Total:",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color="white"
        )
        total_label.pack(side="top",anchor="nw",pady=(self.scaler.scale_pady(39),0))

        category_label = ctk.CTkLabel(
            left_side_container,
            text="Category:",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        category_label.pack(side="top",anchor="nw",pady=(self.scaler.scale_pady(66),0))
      
        description_label = ctk.CTkLabel(
            left_side_container,
            text="Description:",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        description_label.pack(side="top",anchor="nw",pady=(self.scaler.scale_pady(37),0))

        report_label = ctk.CTkLabel(
            left_side_container,
            text="Add to Expenses:",
            font=("Garamond",self.scaler.scale_font(25)),
            text_color='white'
        )   
        report_label.pack(side='bottom',anchor='w',pady=(0,0))

        left_side_container.update_idletasks()

        _container_2_ = ctk.CTkFrame(
            second_parent_frame,
            fg_color="#6F8FAF",
            height=self.scaler.scale_h(30),
            width=self.scaler.scale_w(200)
        )
        _container_2_.pack(side='bottom',anchor='w')
        _container_2_.pack_propagate(False)

        expense_checkbox_yes = ctk.CTkCheckBox(
            _container_2_,
            text='Yes',
            font=("Garamond",self.scaler.scale_font(22)),
            text_color='white',
            corner_radius=0,
            fg_color='#87CEFA',
            hover_color='#87CEFA',
            border_color='#A9A9A9',
            variable=self.checkbox_yes_var,
            command=lambda:toggle_checkbox_yes(self.checkbox_yes_var,self.checkbox_no_var)
        )
        expense_checkbox_yes.pack(side='left')

        expense_checkbox_no = ctk.CTkCheckBox(
            _container_2_,
            text='No',
            font=("Garamond",self.scaler.scale_font(22)),
            text_color='white',
            corner_radius=0,
            fg_color='#87CEFA',
            hover_color='#87CEFA',
            border_color='#A9A9A9',
            variable=self.checkbox_no_var,
            command=lambda:toggle_checkbox_no(self.checkbox_yes_var,self.checkbox_no_var)
        )
        expense_checkbox_no.pack(side='right')

        #----------------------------------------------------------------------------------#
        
        # Children of invoice container
        save_draft_button = ctk.CTkButton(
            invoice_container,
            text="Save draft",
            text_color='white',
            font=("Garamond",self.scaler.scale_font(25)),
            command=None
        )
        save_draft_button.pack(side='left',padx=(self.scaler.scale_padx(25),0))

        save_button = ctk.CTkButton(
            invoice_container,
            text="Save",
            text_color='white',
            font=("Garamond",self.scaler.scale_font(25)),
            command=lambda:self.validate_user_new_expense_data(subject_entry,merchant_entry,date_entry,
                                                        amount_entry,currency_menu,category_menu,description_entry,expense_checkbox_yes,expense_checkbox_no)
        )
        save_button.pack(side='right',padx=(self.scaler.scale_padx(25),self.scaler.scale_padx(50)))
        #-------------------------------------------------------------------------------------------#

    def validate_user_new_expense_data(self,subject,merchant,date,amount,currency,category,description,checkbox_yes,checkbox_no):
        """
        Function to read data from every entry point to check if the data provided 
        is valid or not.
        """
        #-Get the data from the entry fields. Returns type str()
        _subject = subject.get()
        _merchant = merchant.get()
        _date = date.get()
        _amount = amount.get()
        _currency = currency.get()
        _category = category.get()
        _description = description.get("1.0","end").strip()
        _checkbox_yes_selected = checkbox_yes.get()
        _checkbox_no_Selected = checkbox_no.get()
        _current_time = time.strftime("%H:%M:%S")

        if not _subject.strip():
            messagebox.showerror("Error","Subject cannot be empty!")
            return 
        
        if not _merchant.strip():
            messagebox.showerror("Error","Merchant cannot be empty!")
            merchant.focus_set()
            return
        
        if not _date:
            messagebox.showerror("Error","Date connot be empty!")
            date.focus_set()
            return
        
        try:
            _amount = float(amount.get().strip())

        except ValueError:
            messagebox.showerror("Error", "Amount must be a number!")
            amount.delete(0, ctk.END)
            amount.focus_set()
            return
        
        if _currency in ["", None, "Currency"]:
            messagebox.showerror("Error","Please select amount currency!")
            return
        
        if _category in ["", None, "Type"]:
            messagebox.showerror("Error","Please choose expense category!")
            return

        if not _description or _description.isspace():
            messagebox.showerror("Error","Description cannot be empty!")
            return

        if _checkbox_yes_selected == 1:
            _status = "Pending"
            response_code = self.backend.validate_new_expense_request(_subject,_merchant,_date,_amount,_currency,_category,_description,_current_time,_status)

            #-Return the widgets back to beggining state.
            if response_code ==  EXPENSE_REQUESTED_SUCCESFULLY:
                subject.delete(0,ctk.END)
                merchant.delete(0,ctk.END)
                amount.delete(0,ctk.END)
                currency.set("Currency")
                category.set("Type")
                description.delete("1.0","end")
                description.insert("1.0","Enter Description")
                checkbox_yes.deselect()
                checkbox_no.deselect()

        elif _checkbox_no_Selected == 1:
            action = messagebox.askyesno("Warning","Are you sure you want to Hide this Expense ?")
            if action:
                _status = "Hidden"
                response_code = self.backend.validate_new_expense_request(_subject,_merchant,_date,_amount,_currency,_category,_description,_current_time,_status)

                if response_code == HIDDEN_EXPENSE_REQUESTED_SUCCESFULLY:
                    subject.delete(0,ctk.END)
                    merchant.delete(0,ctk.END)
                    amount.delete(0,ctk.END)
                    currency.set("Currency")
                    category.set("Type")
                    description.delete("1.0","end")
                    description.insert("1.0","Enter Description")
                    checkbox_yes.deselect()
                    checkbox_no.deselect()
        else:
            messagebox.showwarning("Action Required!","Please check one of the checkboxes below!")
            return

    def handle_category_selection(self,e,category_menu):
        """
        Function to toggle the combobox widget state based on selection.
        """

        category = category_menu.get()

        if category == "Other":
            category_menu.configure(state="normal")
            category_menu.set("")
        else:
            category_menu.configure(state="readonly")
            category_menu.set(category)


    def get_current_interface(self):
        "Returns Current Working Interface"
        return self.current_interface
    
    def exit_new_expense_interface(self):
        """
        Function to return to the previous interface where the new expense interface was called from
        Homepage,
        Expense History.
        """
        if self.previous_interface == "Homepage":
            self.called_from_object.initialise_homepage()
        
        elif self.previous_interface == "Expense History":
            self.called_from_object.initialise_expense_history()

      