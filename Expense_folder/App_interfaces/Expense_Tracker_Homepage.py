    #-Module to create homepage interface for Expense Tracker Application. 
    #-Developed by:Arben Bajrami 

import customtkinter as ctk 
from Utilities.constants import DATA_NOT_FOUND , DATA_FOUND ,CHART_FIRST_LOAD , CHART_RELOAD , DAY_TO_DAY_CHART_EMPTY,WEEKLY_CHART_EMPTY
from Utilities.chart_manager import Chart_Manager
from Utilities.ETA_helpers import focus_out_treeview,adjust_column_width_treeview,feature_not_implemented,LoadingSimulator
from tkinter import ttk
import threading
from App_interfaces.Expense_Tracker_New_Expense import ExpenseTrackerNewExpense

class ExpenseTrackerHomepage:
    """
    Class to create and manage the Homepage interface
    """
    def __init__(self,parent_window,parent_frame,scaler,backend,icon_manager) -> None:
        
        # Defining the class parameters...
        self.parent_window = parent_window 
        self.parent_frame = parent_frame 
        self.current_interface = "Homepage"
        self.__internal_homepage_counter__ = int(0)
        self.scaler = scaler
        self.backend = backend
        self._style_ = ttk.Style()
        
        # Defines a instance of icon manager.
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

      

    def initialise_homepage(self):
        """
        Function to create the homepage interface structure. 
        """
        # Optimize the master window for homepage and change the working interface variable
        self.parent_window.title("Expense Tracker App | Homepage")
        self.parent_frame.configure(fg_color="#F0EAD6")

        self.__internal_homepage_counter__ += 1
        
        for widgets in self.parent_frame.winfo_children():
            widgets.pack_forget()
        self.parent_frame.update_idletasks()

        self.load_masters_homepage()

    
    def load_masters_homepage(self):
        """
        Function to create all the master frames in Homepage.
        Creates the masters in a respectfull order.
        """
        # A sub-parent frame wich holds 2 frames --> Pending Tasks , Recent Expenses
        top_widget_frame = ctk.CTkFrame(
            self.parent_frame,
            fg_color="#F0EAD6"
        )
        top_widget_frame.pack(pady=10, padx=10, fill="x")

        pending_frame = ctk.CTkFrame(
            top_widget_frame,
            fg_color="#6495ED",
            width=self.scaler.scale_w(564),
            height=self.scaler.scale_h(260)
        )
        pending_frame.pack(side="left", anchor="nw", padx=self.scaler.scale_padx(10), pady=self.scaler.scale_pady(10))
        pending_frame.pack_propagate(False)
        pending_frame.update_idletasks()

        recent_expenses_frame = ctk.CTkFrame(
            top_widget_frame,
            fg_color="#6495ED",
            width=self.scaler.scale_w(651),
            height=self.scaler.scale_h(260)
        )  
        recent_expenses_frame.pack(side="right", anchor="ne", padx=self.scaler.scale_padx(10), pady=self.scaler.scale_pady(10))
        recent_expenses_frame.pack_propagate(False)

        #-------------------#

        # This frame holds a button container to pack 4 buttons. the reason
        # it has another frame to do so is beacuse of GUI events and resizing bugs...

        quick_access_frame = ctk.CTkFrame(
            self.parent_frame,
            fg_color="#6495ED",
            height=self.scaler.scale_h(160)
        )
        quick_access_frame.pack(padx=self.scaler.scale_padx(20), pady=self.scaler.scale_pady(15), fill='x')
        quick_access_frame.pack_propagate(False)

        button_container = ctk.CTkFrame(
            quick_access_frame,
            fg_color="#6495ED",
            height=self.scaler.scale_h(100)
            )
        button_container.pack(side="bottom", fill="x",pady=self.scaler.scale_pady(5),padx=self.scaler.scale_padx(3))
        button_container.pack_propagate(False)

        #-----------------#

        # This frame holds the charts responsible for displaying data visualy.

        diagrams_frame = ctk.CTkFrame(
            self.parent_frame,
            fg_color="#6495ED",
            height=self.scaler.scale_h(358)
        )
        diagrams_frame.pack(side="bottom", padx=self.scaler.scale_padx(20), pady=self.scaler.scale_pady(20), fill="x")
        diagrams_frame.pack_propagate(False)
        diagrams_frame.update_idletasks()

        #----------------#

        # Status messages labels that need an instance before the other children 
        # PF = Pending Frame. Status = Loading...
        # RE = Recent Expenses. Status = Loading...

        pf_status_message = ctk.CTkLabel(
            pending_frame,
            font=("Garamond",self.scaler.scale_font(20),"bold"),
            text="Loading Tasks...",
            text_color='white',
        )

        re_status_message = ctk.CTkLabel(
            recent_expenses_frame,
            text="Loading Expenses...",
            font=("Garamond",self.scaler.scale_font(20),"bold"),
            text_color="white"
        )

        #----------------------------#

        #-Call children function.
        self.parent_frame.update_idletasks()
        #self.parent_frame.after(0,self.load_children_homepage(button_container,quick_access_frame,recent_expenses_frame,pending_frame,diagrams_frame,pf_status_message,re_status_message))

        self.load_children_homepage(button_container,quick_access_frame,recent_expenses_frame,pending_frame,diagrams_frame,pf_status_message,re_status_message)
    
    def load_children_homepage(self,button_container,quick_access_frame,recent_expenses_frame,pending_frame,diagrams_frame,pf_status_message,re_status_message):
        """
        Function to create and pack all the children in homepage masters.
        """
        

        pending_label = ctk.CTkLabel(
            pending_frame,
            text="Pending Financial Overview",
            font=("Garamond", self.scaler.scale_font(25), "bold"),
            text_color="white"
        )
        pending_label.pack(pady=(10, 0), padx=10, anchor="w")
        
        canvas_line = ctk.CTkCanvas(
            pending_frame,
            height = 2,
            bg='white',
            bd=0,
            highlightthickness=0
        )
        canvas_line.pack(fill="x",pady=(self.scaler.scale_pady(5),0))

        # PF = Pending Frame. Status = Loading...
        pf_status_message.pack(expand=True)

        # Loading simulation
        pf_status_message_loading = LoadingSimulator(False,pf_status_message,300)
        pf_status_message_loading.enable_loading()


        recent_expenses_label = ctk.CTkLabel(
            recent_expenses_frame,
            text="Recent Expenses",
            font=("Garamond", self.scaler.scale_font(25), "bold"),
            text_color="white"
        )
        recent_expenses_label.pack(pady=(self.scaler.scale_pady(10), 0), padx=self.scaler.scale_padx(10), anchor="w")

        canvas_line_1 = ctk.CTkCanvas(
            recent_expenses_frame,
            height=2,
            bg="white",
            bd=0,
            highlightthickness=0
        )
        canvas_line_1.pack(fill="x",pady=(self.scaler.scale_pady(5),0))

        # RE = Recent Expenses. Status = Loading...
        re_status_message.pack(expand=True)

        re_status_message_loading = LoadingSimulator(False,re_status_message,300)
        re_status_message_loading.enable_loading()

        quick_access_label = ctk.CTkLabel(
            quick_access_frame,
            text="Quick Access",
            font=("Garamond", self.scaler.scale_font(25), "bold"),
            text_color="white"
        )
        quick_access_label.pack(pady=(self.scaler.scale_pady(10), 0), padx=self.scaler.scale_padx(10), anchor='w')

        canvas_line_2 = ctk.CTkCanvas(
            quick_access_frame,
            height=2,
            bg="white",
            bd=0,
            highlightthickness=0 
        )
        canvas_line_2.pack(fill="x",pady=(self.scaler.scale_pady(5),0))

        new_expense_button = ctk.CTkButton(
            button_container,
            text="+ New Expense",
            font=("Garamond",self.scaler.scale_font(39),'bold'),
            text_color="white",
            corner_radius=10,
            fg_color="#0047AB",
            width=self.scaler.scale_w(274),
            command=lambda :self.new_expense_interface.initialise_new_expense()
        )
        new_expense_button.pack(side='left',padx=(self.scaler.scale_padx(30),self.scaler.scale_padx(20)))

        add_receipt_button = ctk.CTkButton(
            button_container,
            text="+ Add Receipt",
            font=("Garamond",self.scaler.scale_font(39),'bold'),
            text_color="white",
            corner_radius=10,
            fg_color="#0047AB",
            width=self.scaler.scale_w(274),
            command=lambda :feature_not_implemented(None)
        )
        add_receipt_button.pack(side='left',padx=self.scaler.scale_padx(20))

        create_report_button = ctk.CTkButton(
            button_container,
            text="+ Create Report",
            font=("Garamond",self.scaler.scale_font(39),'bold'),
            text_color="white",
            corner_radius=10,
            fg_color="#0047AB",
            width=self.scaler.scale_w(274),
            command=lambda :feature_not_implemented(None)

        )
        create_report_button.pack(side='left',padx=self.scaler.scale_padx(20))
        
        create_trip_button = ctk.CTkButton(
            button_container,
            text="+ Create Trip",
            font=("Garamond",self.scaler.scale_font(39),'bold'),
            text_color="white",
            corner_radius=10,
            fg_color="#0047AB",
            width=self.scaler.scale_w(274),
            command=lambda :feature_not_implemented(None)

        )
        create_trip_button.pack(side='left',padx=(self.scaler.scale_padx(20),self.scaler.scale_padx(30)))

        diagrams_label = ctk.CTkLabel(
            diagrams_frame,
            text="Monthly Report",
            font=("Garamond", self.scaler.scale_font(25), "bold"),
            text_color="white"
        )
        diagrams_label.pack(pady=(self.scaler.scale_pady(10), 0), padx=self.scaler.scale_padx(10), anchor="w")

        canvas_line_3 = ctk.CTkCanvas(
            diagrams_frame,
            height=2,
            bg="white",
            bd=0,
            highlightthickness=0
        )
        canvas_line_3.pack(fill="x",pady=(0,0))

        # DF = Diagrams Frame. Status = Loading...
        df_status_message = ctk.CTkLabel(
            diagrams_frame,
            text="Loading Charts...",
            font=("Garamond", self.scaler.scale_font(20), "bold"),
            text_color="white"
            )
        df_status_message.pack(anchor='center', side='left', padx=self.scaler.scale_padx(100))

        # Loading simulator class for loading labels
        df_status_message_loading = LoadingSimulator(False,df_status_message,250)
        df_status_message_loading.enable_loading()

        container = ctk.CTkFrame(diagrams_frame, fg_color="transparent",height=50,width=200)
        container.pack(anchor='center',side='right' ,padx=(0,self.scaler.scale_padx(100)))
        container.pack_propagate(True)

        # DF = Diagrams Frame. Status = Loading... second message inside a frame.
        df_status_message_2 = ctk.CTkLabel(
            container,
            text="Loading Charts...",
            font=("Garamond", self.scaler.scale_font(20), "bold"),
            text_color="white"
            )
        df_status_message_2.place(x=1,y=17)

        # Loading simulator 
        df_status_message_loading_2 = LoadingSimulator(False,df_status_message_2,250)
        df_status_message_loading_2.enable_loading()


        # Update
        self.parent_frame.update_idletasks()

        # if statement to check wether the parent window is ready to pack the main widgets of the homepage 
        # using after callback.If the internal counter is not less than 2 there is no need for a after callback since 
        # there is a instance of each widget.This after call is needed just to show loading labels... until the main widgets are ready.
        if self.parent_window.winfo_exists():
            if self.__internal_homepage_counter__ < 2:
                self.parent_window.after(2000,lambda:self.recent_user_expenses_data(recent_expenses_frame,re_status_message,re_status_message_loading))
                self.parent_window.after(1900,lambda:self.pending_user_tasks(pending_frame,pf_status_message,pf_status_message_loading)) 
                self.parent_window.after(1900,lambda:self.chart_user_data(diagrams_frame,df_status_message,df_status_message_2,container,df_status_message_loading,df_status_message_loading_2))
            else:
                self.chart_user_data(diagrams_frame,df_status_message,df_status_message_2,container,df_status_message_loading,df_status_message_loading_2)
                self.recent_user_expenses_data(recent_expenses_frame,re_status_message,re_status_message_loading)
                self.pending_user_tasks(pending_frame,pf_status_message,pf_status_message_loading)


    def pending_user_tasks(self,master,status_message,pf_status_message_loading):
        """
        Function that updates the pending frame to display user data. 
        pending tasks
        declined expenses...

        Gets proccessed data from the backend algorithm.
        """

        data = self.backend.get_pf_user_data()

        # Checks if the message code returns no data.
        if data == DATA_NOT_FOUND:
            pf_status_message_loading.stop()
            status_message.configure(text="There aren't any Pending Tasks.")
        
        # Checks if the message code returns data to display them into their parent label.
        elif isinstance(data,list):
            if DATA_FOUND in data:
                status_message.pack_forget()
                master.update_idletasks()
                master.update()

                # Unpacks data from the returned list and the dictionary
                dict_of_tasks = data[1]
                pending_tasks = dict_of_tasks["Pending"]
                unreported_expenses = dict_of_tasks["Hidden"]
                declined_expenses = dict_of_tasks["Declined"]
                hidden_status_expenses = dict_of_tasks["Approved \nHidden"]

                
                container_in_pending_frame = ctk.CTkFrame(
                    master,
                    fg_color="#6495ED",
                    width= self.scaler.scale_w(280)  ,
                    )
                container_in_pending_frame.pack(fill='y',side='left',padx=3,pady=1)

                # Cache used for intializing and storing the images used in the labels.
                
                # Pending label icon
                _pending_icon = self.icon_manager.get_image("Main App","Pending") 
                _pending_icon.configure(size=(self.scaler.scale_w(27),self.scaler.scale_h(27)))
                
                # Unreported label icon.
                _unreported_icon = self.icon_manager.get_image("Main App","Unreported")
                _unreported_icon.configure(size=(self.scaler.scale_w(26),self.scaler.scale_h(26)))

                # Declined label icon
                _declined_icon = self.icon_manager.get_image("Main App","Declined")
                _declined_icon.configure(size=(self.scaler.scale_w(25),self.scaler.scale_h(25)))

                _hidden_icon = self.icon_manager.get_image("Main App","Hidden")
                _hidden_icon.configure(size=(self.scaler.scale_w(27),self.scaler.scale_h(27)))

                pending_task_label = ctk.CTkLabel(
                        container_in_pending_frame,
                        image=_pending_icon,
                        compound="left",
                        text="  Pending Approval",
                        font=("Garamond",self.scaler.scale_font(20)),
                        text_color='white'                          
                    )
                pending_task_label.pack(padx=13,pady=(self.scaler.scale_pady(15),0),anchor='w')
                

                unreported_expenses_label = ctk.CTkLabel(
                        container_in_pending_frame,
                        image=_unreported_icon,
                        compound='left',
                        text="  Unreported Expenses",
                        font=("Garamond",self.scaler.scale_font(20)),
                        text_color='white'                          
                    )
                unreported_expenses_label.pack(padx=13,pady=(self.scaler.scale_pady(15),0),anchor='w')

                declined_expenses_label = ctk.CTkLabel(
                        container_in_pending_frame,
                        image=_declined_icon,
                        compound="left",
                        text="  Declined Expenses",
                        font=("Garamond",self.scaler.scale_font(20)),
                        text_color='white'                          
                    )
                declined_expenses_label.pack(padx=13,pady=(self.scaler.scale_pady(15),0),anchor='w')

                hidden_status_label = ctk.CTkLabel(
                        container_in_pending_frame,
                        image=_hidden_icon,
                        compound="left",
                        text="  Hidden Status Expenses",
                        font=("Garamond",self.scaler.scale_font(20)),
                        text_color='white'                          
                    )
                hidden_status_label.pack(padx=13,pady=(self.scaler.scale_pady(15),0),anchor='w')

                pending_tasks_value_label = ctk.CTkLabel(
                        master,
                        text=f"{pending_tasks}",
                        font=("Garamond",self.scaler.scale_font(25)),
                        text_color='white'                          
                    )
                pending_tasks_value_label.pack(padx=13,pady=(self.scaler.scale_pady(15),0),anchor='e')
            
                unreported_expenses_value_label = ctk.CTkLabel(
                        master,
                        text=f"{unreported_expenses}",
                        font=("Garamond",self.scaler.scale_font(25)),
                        text_color='white'                          
                    )
                unreported_expenses_value_label.pack(padx=13,pady=(self.scaler.scale_pady(15),0),anchor='e')
            
                declined_expenses_value_label = ctk.CTkLabel(
                        master,
                        text=f"{declined_expenses}",
                        font=("Garamond",self.scaler.scale_font(25)),
                        text_color='white'                          
                    )
                declined_expenses_value_label.pack(padx=13,pady=(self.scaler.scale_pady(15),0),anchor='e')
            
                hidden_status_value_label = ctk.CTkLabel(
                        master,
                        text=f"{hidden_status_expenses}",
                        font=("Garamond",self.scaler.scale_font(25)),
                        text_color='white'                          
                    )
                hidden_status_value_label.pack(padx=13,pady=(self.scaler.scale_pady(15),0),anchor='e')

                master.update_idletasks()

    def recent_user_expenses_data(self,master,status_message,re_status_message_loading):
        """
        Function that updates the recent expenses frame to dislpay user data.
        recent expenses treeview widget.

        Gets proccessed data from the backend algorithm.
        """
        data = self.backend.get_re_user_data()

        # Checks if the message code returns no data.
        if data == DATA_NOT_FOUND:
            re_status_message_loading.stop()
            status_message.configure(text="There aren't any new Expenses")
        
        # Checks if the message code returns data to be displayed into the Treeview widget.
        elif DATA_FOUND in data:

            # Declares another variable to hold the values of the recent expenses
            expenses = data[1]
            status_message.pack_forget()
            master.update_idletasks()

            # Value of the scaled Text using the responsive Module
            text_size_for_row = self.scaler.scale_font(15)
            text_size_for_header = self.scaler.scale_font(20)

            # Initialises ttk.Style module for styling the Treeview
            self._style_.theme_use("default")

            self._style_.configure(
                    "Recent.Treeview",
                    background="#6495ED", 
                    rowheight=35,
                    fieldbackground="#6495ED",
                    font=("Garamond",text_size_for_row),
                    relief='raised',
                    foreground="white"
                )

            self._style_.map(
                    "Recent.Treeview",
                    background=[("selected", "#89CFF0"),], 
                    foreground=[("selected", "black"),]  
                )  
                        
            self._style_.map(
                    "Recent.Treeview.Heading",
                    background=[("active","#6495ED")]
                )
                        
            self._style_.configure(
                    "Recent.Treeview.Heading",
                    background="#6495ED",  
                    foreground="white",
                    relief='flat',   
                    font=("Garamond", text_size_for_header)
                )
            # ---

            Columns = ("Subject","Category","Time","Amount")
            recent_expense_data = ttk.Treeview(master, columns=Columns, show="headings",style="Recent.Treeview",height=5)
            recent_expense_data.pack(expand=True,padx=0,pady=(0,0),fill="both")

            # Gui events nessecary for the Treeview widget
            recent_expense_data.bind("<FocusOut>",lambda e:focus_out_treeview(event= e,treeview=recent_expense_data,Columns=Columns))

            row_data = {}

            # Inserts the rows for the Treeview.
            for dt, row in expenses:
                item_id = recent_expense_data.insert("", "end", values=row)
                row_data[item_id] = dt

            # Gui event for adjusting the size of the columns
            for col in Columns:
                recent_expense_data.heading(
                    col, text=col,anchor="w",command=lambda c=col: adjust_column_width_treeview(col_name=c,treeview=recent_expense_data,Columns=Columns,font_family="Garamond",
                                                                                                font_size=15
                                                                                                                        ))
                recent_expense_data.column(col,anchor="w",width=100)

    def chart_user_data(self,master,status_message_1,status_message_2,status_master,df_status_message_loading,df_status_message_loading_2):
        """
        Function to initialise a instance of the charts widget.
        If there is any data to display with the charts the object will return a message code 
        do decide what the master frame will show.

        In case there is no data for the charts to show the df labels will be updatet to
        show a status message.
        """

        # Creates the instance of the Chart manager object
        _chart_ = Chart_Manager(master=master,scaler=self.scaler,update_ui_func=None,backend=self.backend)
        threading.Thread( target=_chart_.start_chart_manager(),daemon=True).start()

        response_messages = _chart_.get_charts()

        # The response message that the object returns is splittet in different variables
        code = response_messages[0]
        day_to_day_chart = response_messages[1] 
        weekly_chart = response_messages[2]     

        # Checks if the message code returns the value wich means if the charts are loaded for the first time.
        # (When app starts up for the first time).
        if code == CHART_FIRST_LOAD:
            status_message_1.pack_forget()
            status_message_2.pack_forget()
            status_master.pack_forget()
            master.update_idletasks()

            # If their status data is empty it updates the status messages.
            # Otherwise the charts are packed into diagrams frame (master).
            if day_to_day_chart == DAY_TO_DAY_CHART_EMPTY and weekly_chart == WEEKLY_CHART_EMPTY:

                
                # Repack the message labels
                df_status_message_loading.stop()
                status_message_1.configure(text="No expenses this week.")
                status_message_1.pack(anchor='center', side='left', padx=self.scaler.scale_padx(100))
                

                status_master.pack(anchor='center',side='right' ,padx=(0,self.scaler.scale_padx(100)))
                df_status_message_loading_2.stop()
                status_message_2.configure(text="No expenses this month.")
                status_message_2.place(x=1,y=17)
            else:
                day_to_day_chart.pack(padx=(0,0), pady=10, side="left")
                weekly_chart.pack(padx=(0,1), pady=10, anchor='e') 

        # If there is a instance existing of this object it chaches the status labels.
        elif code == CHART_RELOAD:
            status_message_1.pack_forget()
            status_message_2.pack_forget()

            # Checks if the status data is empty it updates the status messages.
            # Otherwise it packs the already existing instance of this object 
            if day_to_day_chart == DAY_TO_DAY_CHART_EMPTY and weekly_chart == WEEKLY_CHART_EMPTY:
                status_message_1.configure(text="No expenses this week.")
                status_message_2.configure(text="No expenses this month.")
            
            else:
                day_to_day_chart.pack(padx=(0,0), pady=10, side="left")
                weekly_chart.pack(padx=(0,1), pady=10, anchor='e') 

    def get_current_interface(self):
        "Returns Current Working Interface"
        return self.current_interface