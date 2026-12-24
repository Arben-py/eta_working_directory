    #-Module to create Expense History interface in Expense Tracker Application.
    #-Developed by:Arben Bajrami


import customtkinter as ctk 
from __widgets__._tooltip_ import CTkToolTip
from tkinter import ttk
from Utilities.ETA_helpers import *
from App_interfaces.Expense_Tracker_New_Expense import ExpenseTrackerNewExpense
from __widgets__._overlaydialog_ import OverlayDialog 



class ExpenseTrackerHistory:
    """
    Class to create and manage the Expense History interface
    """
    def __init__(self,parent_window,parent_frame,scaler,backend,icon_manager) -> None:
        
        # Defining the class parameters...
        self.parent_window = parent_window 
        self.parent_frame = parent_frame 
        self.scaler = scaler
        self.backend = backend 
        self._style_ = None 
        self.current_interface = "Expense History"

        # Defines an instance of icon manager
        self.icon_manager = icon_manager

        # Creates an instance of the New expense interface. 
        self.new_expense_interface = ExpenseTrackerNewExpense(
            self.parent_window,
            self.parent_frame,
            self.scaler,
            self.backend,
            self.current_interface,
            self,
            self._style_,
            self.icon_manager

        )



    def initialise_expense_history(self):
        """
        Function to create the expense history interface structure. 
        """
        # Optimize the master window for expense history and change the working interface variable
        self.parent_window.title("Expense Tracker App | Expense History")
        self.parent_frame.configure(fg_color="#F0EAD6")

        for widgets in self.parent_frame.winfo_children():
            widgets.pack_forget()
        self.parent_frame.update_idletasks()

        self.load_expense_history()

    def load_expense_history(self):
        """
        Function wich creates the whole interface for the Expense History.
        Beacuse there arent a lot of widgets and its a simple layout i will use 
        this function for all the interface.
        """
        # defining icons
        _normal_view_details_icon = self.icon_manager.get_image("Main App","Normal_view_details_icon") 
        _normal_view_details_icon.configure(size=(self.scaler.scale_w(40),self.scaler.scale_h(40)))

        _on_hover_view_details_icon = self.icon_manager.get_image("Main App","On_hover_view_details_icon") 
        _on_hover_view_details_icon.configure(size=(self.scaler.scale_w(40),self.scaler.scale_h(40)))


       
        #-Premature instance of the treeview widget used for button commands...
        _columns = ("Subject", "Merchant","Description","Amount", "Time", "Date", "Status")
        expenses_data = ttk.Treeview()


        header_container = ctk.CTkFrame(
            self.parent_frame,
            height=self.scaler.scale_h(99),
            width=self.scaler.scale_w(1349),
            fg_color="#6495ED",
            corner_radius=0
        )
        header_container.pack(anchor='w')
        header_container.pack_propagate(False)
        header_container.update_idletasks()

        expenses_label = ctk.CTkLabel(
            header_container,
            text="Expenses",
            font=("Garamond", self.scaler.scale_font(50), "bold"),
            text_color="white"
        )
        expenses_label.pack(pady=self.scaler.scale_pady(20),padx=self.scaler.scale_padx(25),side='left' )

        expense_details = ctk.CTkButton(
            header_container,
            image=_normal_view_details_icon,
            text="",
            text_color="white",
            fg_color='transparent',
            hover_color="#6495ED",
            width=self.scaler.scale_w(40),                          
            height=self.scaler.scale_h(40),
            corner_radius=10,
            cursor="hand2",
            command=lambda:self.call_selection_check(expenses_data)
        )
        expense_details.pack(side='right', pady=(self.scaler.scale_pady(5), 0), padx=10)
        expense_details.bind("<Enter>",lambda event:focus_in_button(event,expense_details,_on_hover_view_details_icon))
        expense_details.bind("<Leave>",lambda event:focus_out_button(event,expense_details,_normal_view_details_icon))
        CTkToolTip(expense_details,message="View Expense Info",text_size=self.scaler.scale_font(15))

        new_expense_button = ctk.CTkButton(
            header_container,
            text="+ New Expense",
            font=("Garamond",self.scaler.scale_font(20)),
            corner_radius=5,
            text_color="#FFDEAD",
            fg_color="#224C99",
            hover_color="#2B6CB0",
            command=lambda:self.new_expense_interface.initialise_new_expense()
        )
        new_expense_button.pack(side='right', pady=(self.scaler.scale_pady(5), 0), padx=(0,self.scaler.scale_padx(20)))
        
        scrollbar = ctk.CTkScrollbar(
            self.parent_frame, 
            orientation="vertical", 
            command=expenses_data.yview,
            button_color='#A9A9A9',
            button_hover_color="#7393B3",
            corner_radius=0
            )
        scrollbar.pack(side="right", fill="y")
    

        #Inicialize the style of the Treeview
        style = ttk.Style()
        style.theme_use("default")
        scaled_expense_heading_text = self.scaler.scale_font(20)
        scaled_expense_row_text = self.scaler.scale_font(23)

        style.configure(
            "Expenses.Treeview",  
            background="#F0EAD6",
            foreground="black",   
            rowheight=50,
            fieldbackground="#F0EAD6",
            font=("Garamond", scaled_expense_row_text),
            relief='flat'
        ) 

        style.map(
            "Expenses.Treeview",
            background=[("selected", "#89CFF0")], 
            foreground=[("selected", "white")]  
        )

        style.configure(
            "Expenses.Treeview.Heading",
            background="#A7C7E7", 
            foreground="black",
            relief='flat',
            font=("Arial", scaled_expense_heading_text, "bold")
        )

        #-Update the existing instance of the treeview 
        expenses_data = ttk.Treeview(self.parent_frame, columns=_columns, show="headings", height=30, style="Expenses.Treeview",)

        # Bind events and updates
        expenses_data.bind("<Configure>",lambda e:update_text_based_on_status(e,expenses_data))
        expenses_data.bind("<<TreeviewSelect>>",lambda e:update_theme_based_on_selected_row(e,style,expenses_data,"Expense History"))
        expenses_data.bind("<FocusOut>",lambda event:focus_out_treeview(event,expenses_data,_columns))

        expenses_data.pack(expand=True,fill='both',)
        expenses_data.update_idletasks()

        #--Database command required here to fetch data from local server...
        #--This is a test command...
        rows = self.backend.get_user_expense_history()

        # Inserts fetched rows from database into treeview widget
        for row in rows:
            expenses_data.insert("","end",values=row)
        
        # Sets command and configures small ui details...
        for col in _columns:
            width = 160 if col == "Description" else 120
            expenses_data.heading(col, text=col,command=lambda col=col:adjust_column_width_treeview(col,expenses_data,_columns,"Garamond",scaled_expense_row_text))
            expenses_data.column(col, anchor="center",width=width )

        #-Define the button command after the treeview is updatet
        #expense_details.configure(command=lambda:self.call_selection_check(expenses_data))

        
    def call_selection_check(self,treeveiw):
        """
        Function to call check_selection_based_on_interface from ETA_helpers.
        """
        response = check_selection_based_on_interface(None,self.current_interface,treeveiw)

        if isinstance(response,list):
            status_bool = response[0]
            expense_id = response[1]

            if status_bool == True:
                self.open_dialog_window(expense_id)

    def open_dialog_window(self,_ex_id):
        """
        Function to open the dialog to overview the details of the expense.
        """
        dialog_window_obj = OverlayDialog(
                    self.parent_window,
                    width=self.scaler.scale_w(800),
                    height=self.scaler.scale_w(500)
                    )
        dialog_window_obj.show()

        #-For future Developers and Updates 
        #-full tuple structure (owner of expense , subject , status change time, requested time  , current status )

        _data_ = self.backend.get_expense_details_data(_ex_id)
        
        #-Unpack data from _data_ list wich [0] is a tuple
        owner_of_expense, subject, status_change_time, requested_time, current_status = _data_[0]

        self.load_masters_dialog_window(dialog_window_obj,_ex_id,subject,requested_time,status_change_time,current_status,owner_of_expense)


    def load_masters_dialog_window(self,master,_ex_id,subject,requested_time,status_change_time,current_status,owner_of_expense):
        """
        Function to load all the masters of the dialog window.
        """

        header_frame = ctk.CTkFrame(
            master.container,
            fg_color="#6F8FAF",
            corner_radius=15,
            border_color='white'
        )    
        header_frame.pack(side='top', fill="x",padx=10,pady=(10,0))
        header_frame.pack_propagate(True)


        left_side_container = ctk.CTkFrame(
            master.container,
            fg_color="#6F8FAF",
            height=self.scaler.scale_w(280),
            corner_radius=15,
            border_width=2,
            border_color='white'
        )
        left_side_container.pack(side='bottom',fill='x',padx=(self.scaler.scale_padx(60)),pady=(0,self.scaler.scale_pady(40)))
        left_side_container.pack_propagate(False)

        right_side_container = ctk.CTkFrame(
            left_side_container,
            fg_color="#6F8FAF",
            corner_radius=15,
            width=self.scaler.scale_w(350)
        )
        right_side_container.pack(side='right',padx=(0,3),fill='y',pady=8)

        self.load_children_dialog_window(
            header_frame,master,_ex_id,left_side_container,right_side_container,subject,requested_time,status_change_time,current_status,owner_of_expense)

    def load_children_dialog_window(
            self,header_master,_main_window,_ex_id,left_side,right_side,subject,requested_time,status_change_time,current_status,owner_of_expense):
        """
        Function to load all the children of the dialog window.
        """

        _normal_leave_icon = self.icon_manager.get_image("Main App","Normal_leave_icon") 
        _normal_leave_icon.configure(size=(self.scaler.scale_w(40),self.scaler.scale_h(40)))

        _on_hover_leave_icon = self.icon_manager.get_image("Main App","On_hover_leave_icon") 
        _on_hover_leave_icon.configure(size=(self.scaler.scale_w(40),self.scaler.scale_h(40)))

    #-Header Section
        expense_title = ctk.CTkLabel(
            header_master,
            text=f"{subject}", 
            font=("Garamond",self.scaler.scale_font(50)),
            text_color='white',
        )
        expense_title.pack(side='left', padx=(self.scaler.scale_padx(30),0),pady=(self.scaler.scale_pady(10),self.scaler.scale_pady(0)))

        canvas_line = ctk.CTkCanvas(
            _main_window.container,
            height=2,
            bg='white',
            bd=0,
            highlightthickness=0
        )
        canvas_line.pack(fill="x", pady=(self.scaler.scale_pady(7), self.scaler.scale_pady(20)), padx=self.scaler.scale_padx(25))

        exit_button = ctk.CTkButton(
            header_master, 
            text="", 
            image=_normal_leave_icon,
            command=lambda:self.close_dialog_window(_main_window),
            fg_color="#6F8FAF",
            hover_color="#6F8FAF",
            width=self.scaler.scale_w(40)
        )
        exit_button.pack(side='right', pady=(self.scaler.scale_pady(5), 0), padx=(0,self.scaler.scale_padx(30)))
        exit_button.bind("<Enter>",lambda e:focus_in_button(e,exit_button,_on_hover_leave_icon))
        exit_button.bind("<Leave>",lambda e:focus_out_button(e,exit_button,_normal_leave_icon))
        CTkToolTip(exit_button,message="Exit",text_size=self.scaler.scale_font(15))

        expense_id_label = ctk.CTkLabel(
            header_master,
            text=f"#{_ex_id}",
            font=("Garamond",self.scaler.scale_font(50)),
            text_color='white',
        )
        expense_id_label.pack(side='left',pady=(self.scaler.scale_pady(18),self.scaler.scale_pady(10)),padx=self.scaler.scale_padx(100))

        expense_status_label = ctk.CTkLabel(
            header_master,
            text=f"{current_status}", 
            font=("Arial",self.scaler.scale_font(24)),
            text_color="white",
            fg_color='red',                                                                   
            corner_radius=10,
        )
        expense_status_label.pack(anchor='e',pady=(self.scaler.scale_pady(25),1),padx=(self.scaler.scale_padx(10),self.scaler.scale_padx(90)))

    # ------------------------------------------------------------------ # 
        
    #-Body...
        expense_details_title_label = ctk.CTkLabel(
            _main_window.container,
            text="Expense Details.",
            text_color="White",
            font=("Garamond",self.scaler.scale_font(40)),
            fg_color="#6F8FAF"
        )
        expense_details_title_label.pack(padx=(self.scaler.scale_padx(63)),side='bottom',pady=(0,self.scaler.scale_pady(10)),anchor='w')


        requested_time_label = ctk.CTkLabel(
            left_side,
            text="Requested on",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color="white"
        )
        requested_time_label.pack(anchor='w',pady=(self.scaler.scale_pady(25),self.scaler.scale_pady(10)),padx=self.scaler.scale_padx(30))

        status_time_change_label = ctk.CTkLabel(
            left_side,
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        status_time_change_label.pack(anchor='w',pady=(self.scaler.scale_pady(25),self.scaler.scale_pady(10)),padx=self.scaler.scale_padx(30))

        owner_label = ctk.CTkLabel(
            left_side,
            text="Owner",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color="white"
        )
        owner_label.pack(anchor='w',pady=(self.scaler.scale_pady(28),self.scaler.scale_pady(20)),padx=self.scaler.scale_padx(30))

        requested_time_value = ctk.CTkLabel(
            right_side,
            text=f"{requested_time}",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color="white"
        )
        requested_time_value.pack(anchor='e',pady=(self.scaler.scale_pady(20),self.scaler.scale_pady(10)),padx=(0,self.scaler.scale_padx(27)))

        status_time_change_value = ctk.CTkLabel(
            right_side,
            text=f"{status_change_time}",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        status_time_change_value.pack(anchor='e',pady=(self.scaler.scale_pady(20),self.scaler.scale_pady(20)),padx=(0,self.scaler.scale_padx(27)))

        owner_value = ctk.CTkLabel(
            right_side,
            text=f"{owner_of_expense}",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        owner_value.pack(anchor='e',pady=(self.scaler.scale_pady(20),self.scaler.scale_pady(10)),padx=self.scaler.scale_padx(27))

        # Bind command after all widgets are created.
        expense_status_label.bind("<Configure>",self._update_status_label(current_status,expense_status_label,status_time_change_label ))

    # ----------------------------------------------------------------------------------------------------------------------------- # 
        

    def close_dialog_window(self,dialog_window):
        """
        Command Function to close dialog window.
        """
        dialog_window.hide()
        #expense_exit_icon_cache["exit_icon_1"] 


    def _update_status_label(self,expense_status,expense_status_label,status_time_change):
        """
        Function to update the theme of the label showing the status of the expense.
        Each status carriers its own theme.
        """
        # Define icons
        _approved_icon = self.icon_manager.get_image("Main App","Approved_expense" ) 
        _approved_icon.configure(size=(self.scaler.scale_w(22),self.scaler.scale_h(22)))

        _pending_icon = self.icon_manager.get_image("Main App","Pending_expense" ) 
        _pending_icon.configure(size=(self.scaler.scale_w(22),self.scaler.scale_h(22)))

        _declined_icon = self.icon_manager.get_image("Main App","Declined_expense" ) 
        _declined_icon.configure(size=(self.scaler.scale_w(22),self.scaler.scale_h(22)))

        _hidden_icon = self.icon_manager.get_image("Main App","Hidden_expense" ) 
        _hidden_icon.configure(size=(self.scaler.scale_w(22),self.scaler.scale_h(22)))

        #--
       
        if expense_status == "Pending":
            expense_status_label.configure(fg_color="Gray",text="Pending")

        elif  expense_status == "Approved":
            status_time_change.configure(text="Approved on")
            expense_status_label.configure(fg_color="green",image=_approved_icon,text=" Approved",compound='left')

        elif expense_status == "Declined":
            status_time_change.configure(text="Declined on")
            expense_status_label.configure(fg_color="red",text=" Declined",image=_declined_icon,compound="left")

        elif expense_status == "Hidden":
            status_time_change.configure(text="Hidden on")
            expense_status_label.configure(fg_color="lightgray",text_color='black',text="Hidden",image=_hidden_icon,compund="left")
        
        elif expense_status == "Approved \nHidden":
            status_time_change.configure(text="Proccessed on")
            expense_status_label.configure(fg_color="#92ad96",text=" 🔒")