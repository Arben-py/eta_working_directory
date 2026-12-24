    #-Module to create Approvals interface in Expense Tracker Application.
    #-Developed by:Arben Bajrami

import customtkinter as ctk 
from __widgets__._tooltip_ import CTkToolTip
from tkinter import messagebox
from tkinter import ttk
from Utilities.ETA_helpers import  *
from __widgets__._overlaydialog_ import OverlayDialog 
from __widgets__._dropdown_button_widget_ import DropdownButton
from Utilities.constants import INSUFFICIENT_BALANCE , EXPENSE_APPROVED_SUCCESSFULLY , EXPENSE_DECLINED_SUCCESSFULLY

class ExpenseTrackerApprovals:
    """
    Class to create and manage the Approvals interface
    """
    def __init__(self,parent_window,parent_frame,scaler,backend,icon_manager) -> None:
        
        # Defining class parameters...
        self.parent_window = parent_window 
        self.parent_frame = parent_frame
        self.scaler = scaler 
        self.backend = backend 
        self.current_interface = "Approvals"

        # Parameters used to store inscances of 
        # treeveiw and the row selected id. 
        self.row_selected = None
        self.treeview = None
        self.dialog_window = None

        # Defines an instance of icon manager 
        self.icon_manager = icon_manager


    def initialise_approvals(self):
        """
        Function to create the approvals interface structure.
        """

        # Optimize the master window for approvals and change the working interface variable
        self.parent_window.title("Expense Tracker App | Approvals")
        self.parent_frame.configure(fg_color="#F0EAD6")

        for widgets in self.parent_frame.winfo_children():
            widgets.pack_forget()
        self.parent_frame.update_idletasks()

        self.load_approvals()

    def load_approvals(self):
        """
        Function wich creates the whole interface for the Approvlas.
        Beacuse there arent a lot of widgets and its a simple layout i will use 
        this function for all the interface.
        """

        # define icons
        _normal_view_details_icon = self.icon_manager.get_image("Main App","Normal_view_details_icon") 
        _normal_view_details_icon.configure(size=(self.scaler.scale_w(40),self.scaler.scale_h(40)))

        _on_hover_view_details_icon = self.icon_manager.get_image("Main App","On_hover_view_details_icon") 
        _on_hover_view_details_icon.configure(size=(self.scaler.scale_w(40),self.scaler.scale_h(40)))

        _normal_filter_icon =  self.icon_manager.get_image("Main App","Normal_filter_icon") 
        _normal_filter_icon.configure(size=(self.scaler.scale_w(40),self.scaler.scale_h(40)))

        _on_hover_filter_icon = self.icon_manager.get_image("Main App","On_hover_filter_icon") 
        _on_hover_filter_icon.configure(size=(self.scaler.scale_w(40),self.scaler.scale_h(40)))

        #-Premature instance of the treeview widget used for button commands...
        _columns = ("Owner","Category","Amount","Date & Time","Description","Status")
        approvals_data = ttk.Treeview()

        def _tooltip_callback():
            """  
            Function to update the text of tooltip widget 
            whenever user choses an option of dropdown button.

           # This is an internal function wich is supposed to be a method of the tooltip in the future versions...
            """
            new_choice = filter_by_button.get_choice()
            tooltip.configure_text(new_text=f"Filter by: {new_choice}")


        header_container = ctk.CTkFrame(
            self.parent_frame,
            height=self.scaler.scale_h(99),
            width=self.scaler.scale_w(1349),
            fg_color="#6495ED",
            corner_radius=0
        )
        header_container.pack(anchor='w',padx=0,pady=0)
        header_container.pack_propagate(False)

        approval_label = ctk.CTkLabel(
            header_container,
            text="Approvals",
            font=("Garamond", self.scaler.scale_font(50), "bold"),
            text_color="white"
        )
        approval_label.pack(pady=self.scaler.scale_pady(20),padx=self.scaler.scale_padx(25),side='left' )

        filter_by_button = DropdownButton(
            master = header_container,
            button_y = (self.scaler.scale_pady(5), 0),
            button_x = self.scaler.scale_padx(10),
            side = 'right',
            image = _normal_filter_icon,
            scaler = self.scaler,
            callback = lambda:_tooltip_callback()
        )
        filter_by_button.initialize_button()
        filter_by_button.button.bind("<Enter>",lambda event:focus_in_button(event,filter_by_button.button,_on_hover_filter_icon))
        filter_by_button.button.bind("<Leave>",lambda event:focus_out_button(event,filter_by_button.button,_normal_filter_icon))
        tooltip =  CTkToolTip(filter_by_button.button,message=f"Filter by: ",text_size=self.scaler.scale_font(15))


        view_details = ctk.CTkButton(
            header_container,
            image=_normal_view_details_icon,
            text="",
            fg_color='transparent',
            hover_color="#6495ED",
            width=self.scaler.scale_w(40),
            height=self.scaler.scale_h(40),
            corner_radius=10,
            cursor="hand2",
            command=lambda:self.call_selection_check(approvals_data)
            
        )
        view_details.pack(side='right', pady=(self.scaler.scale_pady(5), 0), padx=(0,self.scaler.scale_padx(20)))
        view_details.bind("<Enter>",lambda event:focus_in_button(event,view_details,_on_hover_view_details_icon))
        view_details.bind("<Leave>",lambda event:focus_out_button(event,view_details,_normal_view_details_icon))
        CTkToolTip(view_details,message="View Request Details",text_size=self.scaler.scale_font(15))

        scrollbar = ctk.CTkScrollbar(
            self.parent_frame, 
            orientation="vertical", 
            command=approvals_data.yview,
            button_color='#A9A9A9',
            button_hover_color="#7393B3",
            corner_radius=0
            )
        scrollbar.pack(side="right", fill="y")

        #Create style of treeview
        style = ttk.Style()
        style.theme_use("default")
        approvals_heading_scaled_text = self.scaler.scale_font(20)
        approvals_row_scaled_text = self.scaler.scale_font(23)

        style.configure(
            "Approvals.Treeview",  
            background="#F0EAD6",
            foreground="black",   
            rowheight=50,
            fieldbackground="#F0EAD6",
            font=("Garamond", approvals_row_scaled_text),
            relief='flat'
        ) 

        style.map(
            "Approvals.Treeview",
            background=[("selected", "#89CFF0")], 
            foreground=[("selected", "white")]  
        )

        style.configure(
            "Approvals.Treeview.Heading",
            background="#A7C7E7", 
            foreground="black",
            relief='flat',
            font=("Arial", approvals_heading_scaled_text, "bold")
        )

        # Updates the existing instace of the Treeview
        approvals_data = ttk.Treeview(self.parent_frame, columns=_columns, show="headings", height=30, style="Approvals.Treeview")

        # add variable to class parameters
        self.treeview = approvals_data

        # Bind events and updates
        approvals_data.bind("<<TreeviewSelect>>",lambda e:update_theme_based_on_selected_row(e,style,approvals_data,"Approvals"))
        approvals_data.bind("<Configure>",lambda e:update_text_based_on_status(e,approvals_data))
        approvals_data.bind("<FocusOut>",lambda e:focus_out_treeview(e,approvals_data,_columns))

        approvals_data.pack(expand=True,fill='both')
        approvals_data.update_idletasks()

        # Gets data from database.
        rows = self.backend.get_user_approvals_history()

        for col in _columns:
            width = 160 if col == "Description" else 120  
            approvals_data.heading(col, text=col,command=lambda :adjust_column_width_treeview(col,approvals_data,_columns,"Garamond",approvals_row_scaled_text))
            approvals_data.column(col, anchor="center", width=width)
        
        for row in rows:
            approvals_data.insert("", "end", values=row) 
        
    def call_selection_check(self,treeveiw):
        """
        Function to call check_selection_based_on_interface from ETA_helpers.
        """
        response = check_selection_based_on_interface(None,"Approvals",treeveiw)

        if isinstance(response,list):
            status_bool = response[0]
            expense_id = response[1]
            self.row_selected = response[2]
            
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

        # Pass value as class parameter
        self.dialog_window = dialog_window_obj

        #-tuple structure (owner , subject , amount , category , description , time , status)
        _data_ = self.backend.get_user_approvals_details(_ex_id)

        #-Unpack data.
        owner , subject , amount , category , description , time , status = _data_[0]

        self.load_masters_dialog_window(dialog_window_obj,_ex_id,owner , subject , amount , category , description , time , status)
    
    def load_masters_dialog_window(self,master,_ex_id,owner , subject , amount , category , description , time , status):
        """
        Function to load all the masters of the dialog window.
        """
        header_frame =  ctk.CTkFrame(
            master.container,
            fg_color="#6F8FAF",
            corner_radius=15,
            height=50,
        )    
        header_frame.pack(side='top', fill="x",padx=10,pady=(10,0))

        expense_info_container = ctk.CTkFrame(
            master.container,
            fg_color="#6F8FAF",
            height=self.scaler.scale_h(270),
            corner_radius=15,
            border_width=2,
            border_color='white'
        )
        expense_info_container.pack(side='top',fill='x',padx=(self.scaler.scale_padx(60)),pady=(3,self.scaler.scale_pady(15)))
        expense_info_container.pack_propagate(False)

        right_side_container = ctk.CTkFrame(
            expense_info_container,
            fg_color="#6F8FAF",
            corner_radius=15,
            width=self.scaler.scale_w(380)
        )
        right_side_container.pack(side='right',padx=(0,3),fill='y',pady=8)
        right_side_container.pack_propagate(False)

        button_container = ctk.CTkFrame(
            master.container,
            fg_color="#6F8FAF",
            corner_radius=15,
            border_width=2,
            border_color='white'
        )
        button_container.pack(anchor='s',fill='x',padx=(self.scaler.scale_padx(40)),pady=(0,self.scaler.scale_pady(20)))
        button_container.pack_propagate(False)
        
        self.load_children_dialog_window(master,header_frame,expense_info_container,right_side_container,button_container,_ex_id,owner,subject,amount,category,description,time,status)
    
    def load_children_dialog_window(
self,main_window,header_master,expense_info_master,right_side_master,button_master,expense_id,owner,subject,amount,category,description,time,status):
        """
        Function to load all the children of the dialog window.
        """
        _normal_leave_icon = self.icon_manager.get_image("Main App","Normal_leave_icon") 
        _normal_leave_icon.configure(size=(self.scaler.scale_w(40),self.scaler.scale_h(40)))

        _on_hover_leave_icon = self.icon_manager.get_image("Main App","On_hover_leave_icon") 
        _on_hover_leave_icon.configure(size=(self.scaler.scale_w(40),self.scaler.scale_h(40)))

    # Header section 
        expense_title = ctk.CTkLabel(
            header_master,
            text=f"{subject}",
            font=("Garamond",self.scaler.scale_font(50)),
            text_color='white',
        )
        expense_title.pack(side='left', padx=(self.scaler.scale_padx(30),0),pady=(self.scaler.scale_pady(5),0))

        canvas_line = ctk.CTkCanvas(
            main_window.container,
            height=2,
            bg='white',
            bd=0,
            highlightthickness=0
        )
        canvas_line.pack(fill="x", pady=(self.scaler.scale_pady(5), 0), padx=self.scaler.scale_padx(25))

        exit_button = ctk.CTkButton(
            header_master, 
            text="", 
            image=_normal_leave_icon ,
            command=lambda:self.close_dialog_window(main_window),
            fg_color="#6F8FAF",
            hover_color="#6F8FAF",
            width=self.scaler.scale_w(40)
        )
        exit_button.pack(side='right', pady=(self.scaler.scale_pady(5), 0), padx=(0,self.scaler.scale_padx(20)))
        CTkToolTip(exit_button,message="Exit",text_size=self.scaler.scale_font(15))
        exit_button.bind("<Enter>",lambda event:focus_in_button(event,exit_button,_on_hover_leave_icon))
        exit_button.bind("<Leave>",lambda event:focus_out_button(event,exit_button,_normal_leave_icon))

        expense_id_label_approvals = ctk.CTkLabel(
            header_master,
            text=f"#{expense_id}",
            font=("Garamond",self.scaler.scale_font(50)),
            text_color="white",
        )
        expense_id_label_approvals.pack(side='left',pady=(self.scaler.scale_pady(18),self.scaler.scale_pady(10)),padx=self.scaler.scale_padx(100))

        request_status = ctk.CTkLabel(
            header_master,
            text=f"{status}",
            font=("Arial",self.scaler.scale_font(24)),
            text_color="white",
            corner_radius=10,
        )
        request_status.pack(anchor='e',pady=(self.scaler.scale_pady(25),1),padx=(self.scaler.scale_padx(10),self.scaler.scale_padx(90)))
       
        
        # ------------------------------------------------------------------ # 

    # Body 
        expense_details_title = ctk.CTkLabel(
            main_window.container,
            text="Expense Request.",
            text_color="White",
            font=("Garamond",self.scaler.scale_font(40)),
            fg_color="#6F8FAF"
        )
        expense_details_title.pack(padx=(self.scaler.scale_padx(63)),side='top',pady=(self.scaler.scale_pady(17),0),anchor='w')

        amount_label = ctk.CTkLabel(
            expense_info_master,
            text="Amount",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color="white"
        )
        amount_label.pack(anchor='w',pady=(self.scaler.scale_pady(20),0),padx=self.scaler.scale_padx(20))

        expense_category = ctk.CTkLabel(
            expense_info_master,
            text="Category",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        expense_category.pack(anchor='w',pady=(self.scaler.scale_pady(18),0),padx=self.scaler.scale_padx(20))

        expense_description = ctk.CTkLabel(
            expense_info_master,
            text="Description",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color="white"
        )
        expense_description.pack(anchor='w',pady=(self.scaler.scale_pady(18),0),padx=self.scaler.scale_padx(20))

        owner_label = ctk.CTkLabel(
            expense_info_master,
            text="Owner",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color="white"
        )
        owner_label.pack(anchor='w',pady=(self.scaler.scale_pady(30),0),padx=self.scaler.scale_padx(20))

        time_label = ctk.CTkLabel(
            expense_info_master,
            text="Requested on",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        time_label.pack(anchor='w',pady=(self.scaler.scale_pady(18),0),padx=self.scaler.scale_padx(20))

        amount_value = ctk.CTkLabel(
            right_side_master,
            text=f"{amount}",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color="white"
        )
        amount_value.pack(anchor='e',pady=(self.scaler.scale_pady(12),self.scaler.scale_pady(0)),padx=self.scaler.scale_padx(20))

        expense_category_value = ctk.CTkLabel(
            right_side_master,
            text=f"{category}",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color="white"
        )
        expense_category_value.pack(anchor='e',pady=(self.scaler.scale_pady(18),0),padx=self.scaler.scale_padx(20))

        expense_description_value = ctk.CTkLabel(
            right_side_master,
            text=f"{description}",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        expense_description_value.pack(anchor='e',pady=(self.scaler.scale_pady(18),0),padx=self.scaler.scale_padx(20))

        owner_value = ctk.CTkLabel(
            right_side_master,
            text=f"{owner}",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        owner_value.pack(anchor='e',pady=(self.scaler.scale_pady(30),0),padx=self.scaler.scale_padx(20))

        time_label_value = ctk.CTkLabel(
            right_side_master,
            text=f"{time}",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color="white"
        )
        time_label_value.pack(anchor='e',pady=(self.scaler.scale_pady(18),0),padx=self.scaler.scale_padx(20))

        request_status.bind("<Configure>",self._update_status_label(status,request_status,time_label))
    # ------------------------------------------------------------------------- #

    # Footer
        
        approve_button = ctk.CTkButton(
            button_master,
            text="Approve",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color="white",
            corner_radius=8,
            fg_color="#32CD32",
            hover_color="#28A428",
            cursor="hand2",
            command=lambda:self._approve_request(expense_id,main_window)
        )
        approve_button.pack(side='left',padx=self.scaler.scale_padx(20))

        approve_hide_button = ctk.CTkButton(
            button_master,
            text="Approve & Hide",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color="white",
            corner_radius=8,
            hover_color="#066C6C",
            fg_color="#088F8F",
            cursor='hand2',
            command=lambda:feature_not_implemented
        )
        approve_hide_button.pack(side='left',padx=(self.scaler.scale_padx(90),self.scaler.scale_padx(20)))

        decline_button =  ctk.CTkButton(
            button_master,
            text="Decline",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color="white",
            corner_radius=8,
            cursor='hand2',
            fg_color="red",
            hover_color="#B20000",
            command=lambda:self._decline_request(expense_id)
        )
        decline_button.pack(side='right',padx=self.scaler.scale_padx(40))

    def close_dialog_window(self,dialog_window):

        """
        Function to close the dialog window. 
        """
        dialog_window.hide()

    def _update_status_label(self,expense_status,expense_status_label,status_time_change):
        """
        Function to update the theme of the label showing the status of the expense.
        Each status carriers its own theme.
        """

        _approved_icon = self.icon_manager.get_image("Main App","Approved_expense" ) 
        _approved_icon.configure(size=(self.scaler.scale_w(22),self.scaler.scale_h(22)))

        _pending_icon = self.icon_manager.get_image("Main App","Pending_expense" ) 
        _pending_icon.configure(size=(self.scaler.scale_w(22),self.scaler.scale_h(22)))

        _declined_icon = self.icon_manager.get_image("Main App","Declined_expense" ) 
        _declined_icon.configure(size=(self.scaler.scale_w(22),self.scaler.scale_h(22)))

        _hidden_icon = self.icon_manager.get_image("Main App","Hidden_expense" ) 
        _hidden_icon.configure(size=(self.scaler.scale_w(22),self.scaler.scale_h(22)))
        
        if expense_status == "Pending":
            expense_status_label.configure(fg_color="Gray",text=" Pending",text_color='black',image=_pending_icon ,compound="left")
            status_time_change.configure(text="Requested on")

        elif expense_status == "Approved":
            expense_status_label.configure(fg_color="green",image=_approved_icon,text=" Approved",compound='left')
            status_time_change.configure(text="Approved on")

        elif expense_status == "Declined":
            expense_status_label.configure(fg_color="red",text="Declined",image=_declined_icon,compound="left")
            status_time_change.configure(text="Declined on")

        elif expense_status == "Hidden":
            status_time_change.configure(text="Hidden on")
            expense_status_label.configure(fg_color="gray",text_color='black',text=" Hidden",image=_hidden_icon,compound="left")

        elif expense_status == "Approved \nHidden":
            expense_status_label.configure(fg_color="#92ad96",text="Approved 🔒")

    def _approve_request(self,expense_id,messagebox_master):
        """
        Function to send a approve request to the backend code
        """
        def __callback__(percentage:float) -> bool:
            action = messagebox.askyesno(
                "Warning!",f"This expense spends {percentage:.2f}% of your balance! \nDo you want to Approve expense?"
                                         ,parent=messagebox_master.container)
            return action
            

        response_code = self.backend.handle_approve_expense_request(expense_id,__callback__)

        if response_code == INSUFFICIENT_BALANCE:
            messagebox.showerror(
                "Error","Application does not allow approving Expenses that are larger then the Balance!",parent= messagebox_master.container)
        
        elif response_code == EXPENSE_APPROVED_SUCCESSFULLY:

            # Update treeview manually after expense status changet
            current_row = self.treeview.item(self.row_selected[0])["values"]
            updated_values = list(current_row) 
            updated_values[5] = "✅ Approved"  
            self.treeview.item(self.row_selected[0], values=updated_values)
            self.close_dialog_window(self.dialog_window)

    def _decline_request(self,expense_id):
        """
        Function to send a decline request to the backend code.
        """
       
        response_code = self.backend.handle_decline_expense_request(expense_id)

        if response_code == EXPENSE_DECLINED_SUCCESSFULLY:

            # update treeviw
            current_row = self.treeview.item(self.row_selected[0])["values"]
            updated_values = list(current_row) 
            updated_values[5] = "❌ Declined" 
            self.treeview.item(self.row_selected[0], values=updated_values)
            self.close_dialog_window(self.dialog_window)


    def _count_widgets(self,parent, widget_type):
        count = 0

        for widget in parent.winfo_children():
            if isinstance(widget, widget_type):
                count += 1

            count += self._count_widgets(widget, widget_type)

        return count


        
    
   