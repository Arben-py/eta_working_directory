    #-Module to create User Profile interface
    #-Developed by:Arben Bajrami 

import customtkinter as ctk 
from Utilities.ETA_helpers import *

ctk.deactivate_automatic_dpi_awareness = True

class ExpenseTrackerUserProfile:
    """
    Class to create and manage User Profile interface. 
    """
    def __init__(self,parent_window,parent_frame,scaler,backend,icon_manager) -> None:

        #-Define class attributes. 
        self.parent_window = parent_window 
        self.parent_frame = parent_frame 
        self.scaler = scaler 
        self.backend = backend 
        self.current_interface = "Profile"

        # Defines an instance of icon manager
        self.icon_manager = icon_manager

    def initialise_user_profile(self):
        """
        Function to create the user profile interface structure. 
        """
        # Optimise the parent frame for user profile 
        self.parent_window.title("Expense Tracker App | Profile")
        self.parent_frame.configure(fg_color="#F0EAD6")

        for widgets in self.parent_frame.winfo_children():
            widgets.pack_forget()
        self.parent_frame.update_idletasks()

        self.load_masters_user_profile()

    def load_masters_user_profile(self):
        """
        Function to create all masters in user profile interface. 
        """

        # Vertical container on left side to hold the 2 small panels...
        left_container = ctk.CTkFrame(
            self.parent_frame,
            fg_color="#F0EAD6",
            width=320

        )
        left_container.pack(fill="y",side='left',padx=(self.scaler.scale_padx(60),0),pady=self.scaler.scale_pady(40))
        left_container.pack_propagate(False)

        profile_control_panel = ctk.CTkFrame(
            left_container,
            fg_color="#6495ED",
            corner_radius=15,
            height=self.scaler.scale_h(320),
            border_color='gray',
            border_width=2
        )
        profile_control_panel.pack(fill='x',padx=self.scaler.scale_padx(20),pady=self.scaler.scale_pady(20))
        profile_control_panel.pack_propagate(False)

        heading_control_panel = ctk.CTkFrame(
            profile_control_panel,
            fg_color="#6495ED",
            height=self.scaler.scale_h(70)
        )
        heading_control_panel.pack(fill='x',padx=5,pady=(10,0))
        heading_control_panel.pack_propagate(False)

        application_preferences = ctk.CTkFrame(
            left_container,
            fg_color="#6495ED",
            corner_radius=15,
            height=self.scaler.scale_w(190),
            border_color='gray',
            border_width=2
        )
        application_preferences.pack(fill='x',padx=self.scaler.scale_padx(20),pady=self.scaler.scale_pady(20),side='bottom')
        application_preferences.pack_propagate(False)

        # Frame shows wich setting of profile the user has opened.
        interface_viewer = ctk.CTkFrame(
            self.parent_frame,
            fg_color="#6495ED",
            width=self.scaler.scale_w(700),
            height=self.scaler.scale_h(650),
            corner_radius=15,
            border_color='gray',
            border_width=2
        )
        interface_viewer.pack(padx=self.scaler.scale_padx(65),pady=self.scaler.scale_pady(40),anchor='center',side='left')
        interface_viewer.pack_propagate(False)

        interface_viewer_heading = ctk.CTkFrame(
            interface_viewer,
            fg_color="#6495ED",
            height=self.scaler.scale_h(120),
            width=self.scaler.scale_w(500)
        )
        interface_viewer_heading.pack(fill="x",anchor="n",padx=5,pady=(10,0))
        interface_viewer_heading.pack_propagate(False)

        canvas_line_of_IV = ctk.CTkCanvas(
            interface_viewer,
            height = 2,
            bg='white',
            bd=0,
            highlightthickness=0,
        )
        canvas_line_of_IV.pack(side='top',fill="x",pady=(5,0),padx=7)  

        interface_viewer_left_side = ctk.CTkFrame(
            interface_viewer,
            fg_color="#6495ED",
            width=self.scaler.scale_w(360)
        )
        interface_viewer_left_side.pack(side='left',fill='y',pady=10,padx=5)
        interface_viewer_left_side.pack_propagate(False)

        interface_viewer_right_side = ctk.CTkFrame(
            interface_viewer,
            fg_color="#6495ED",
            width=self.scaler.scale_w(360)
        )
        interface_viewer_right_side.pack(side='right',fill='y',pady=10,padx=5)
        interface_viewer_right_side.pack_propagate(False)

        self.parent_frame.update_idletasks()

        self.load_user_profile_children(
            profile_control_panel,heading_control_panel,application_preferences,interface_viewer_heading,interface_viewer_left_side,interface_viewer_right_side)

    def load_user_profile_children(
            self,profile_control_master,heading_master,application_preferences_master,interface_viewer_heading,interface_viewer_left_side,interface_viewer_right_side):
        """
        Function to laod all children of user profile.
        """

        _normal_exit_icon = self.icon_manager.get_image("Main App","Normal_exit_icon") 
        _normal_exit_icon.configure(size=(self.scaler.scale_w(60),self.scaler.scale_h(60)))

        _on_hover_exit_icon = self.icon_manager.get_image("Main App","On_hover_exit_icon") 
        _on_hover_exit_icon.configure(size=(self.scaler.scale_w(60),self.scaler.scale_h(60)))

        _default_profile_interface_viewer = self.icon_manager.get_image("Main App","Default_profile_pic") 
        _default_profile_interface_viewer.configure(size=(self.scaler.scale_w(100),self.scaler.scale_h(100)))

        _default_profile_control_panel = self.icon_manager.get_image("Main App","Default_profile_pic")
        _default_profile_control_panel.configure(size=(self.scaler.scale_w(65),self.scaler.scale_h(65)))

        #    Structure of dict = {
        #    "Username":username_email[0],
        #    "Email":username_email[1],
        #    "Id":user_id,
        #    "Role":user_role[0],
        #    "Income":_income,
        #    "Balance":_balance,
        #    "Joined":_joined
        #     }

        profile_data = self.backend.get_user_profile()
        
        
        # hpc = heading_profile_control
        # hap = heading_application_preferences 
        # IV = interface viewer


    # Profile control panel GUI children...
        heading_profile_pic = ctk.CTkLabel(
            heading_master,
            text=" ",
            image=_default_profile_control_panel,
            compound='left',
        )
        heading_profile_pic.pack(side='left',padx=0,pady=(0,0))

        username_hpc = ctk.CTkLabel(
            heading_master,
            text=f"{profile_data["Username"]}",
            text_color='white',
            font=("Garamond",self.scaler.scale_font(25))
        )
        username_hpc.pack(side='top',anchor='w',padx=5,pady=(self.scaler.scale_pady(15),0))

        email_hpc = ctk.CTkLabel(
            heading_master,
            text=f"{profile_data["Email"]}",
            text_color="#D3D3D3",
            font=("Garamond",self.scaler.scale_font(22))
        )
        email_hpc.pack(side='bottom',anchor='w',padx=0,pady=(2,0))

        canvas_line_of_hpc = ctk.CTkCanvas(
            profile_control_master,
            height = 2,
            bg='white',
            bd=0,
            highlightthickness=0,
        )
        canvas_line_of_hpc.pack(fill="x",pady=(5,0),padx=7)

        my_profile_button = ctk.CTkButton(
            profile_control_master,
            text="  My profile",
            corner_radius=15,
            font=("Garamond",self.scaler.scale_font(25)),
            height=self.scaler.scale_h(35),
            anchor='w',
        )
        my_profile_button.pack(fill="x",padx=self.scaler.scale_padx(15),pady=(self.scaler.scale_pady(17),0))

        manage_accounts_button = ctk.CTkButton(
            profile_control_master,
            text="  Manage Accounts",
            corner_radius=15,
            font=("Garamond",self.scaler.scale_font(25)),
            height=self.scaler.scale_h(35),
            anchor='w',
            command=lambda :feature_not_implemented()
        )
        manage_accounts_button.pack(fill="x",padx=self.scaler.scale_padx(15),pady=(self.scaler.scale_pady(17),0))

        notifications = ctk.CTkComboBox(
            profile_control_master,
            corner_radius=15,
            font=("Garamond",self.scaler.scale_font(25)),
            height=self.scaler.scale_h(35),
            state="readonly",
            fg_color="#3b8ed0",
            text_color='white',
            button_color="#7393B3",
            border_color="#7393B3",
            values=["Allow","Dont Allow"],
            command=lambda :feature_not_implemented()
        )
        notifications.pack(fill="x",padx=self.scaler.scale_padx(15),pady=(self.scaler.scale_pady(17),0))
        notifications.set(" Notifications")
        notifications.update_idletasks()

        log_out_button = ctk.CTkButton(
            profile_control_master,
            text="  Log Out",
            corner_radius=15,
            font=("Garamond",self.scaler.scale_font(25)),
            height=self.scaler.scale_h(35),
            anchor='w',
            command=lambda:self.ask_logout()

        )
        log_out_button.pack(fill="x",padx=self.scaler.scale_padx(15),pady=(self.scaler.scale_pady(17),0))

    # ------------------------------------------------------#
        
    # Preferences panel GUI children...
        heading_application_preferences = ctk.CTkLabel(
            master=application_preferences_master,
            text="Preferences",
            font=("Garamond",self.scaler.scale_font(35)),
            text_color="white"
        )
        heading_application_preferences.pack(side="top",anchor="w",padx=self.scaler.scale_padx(10),pady=(self.scaler.scale_pady(10),0))

        canvas_line_of_hap = ctk.CTkCanvas(
            application_preferences_master,
            height = 2,
            bg='white',
            bd=0,
            highlightthickness=0,
        )
        canvas_line_of_hap.pack(fill="x",pady=(5,0),padx=5)

        manage_theme_button = ctk.CTkComboBox(
            application_preferences_master,
            font=("Garamond",self.scaler.scale_font(25)),
            corner_radius=15,
            width=250,
            height=35,
            fg_color="#3b8ed0",
            cursor='hand2',
            border_color="#7393B3",
            text_color='white',
            button_color="#7393B3",
            command=lambda e:feature_not_implemented(e),
            state="readonly"
        )
        manage_theme_button.pack(anchor="w",padx=(self.scaler.scale_padx(20),0),pady=(self.scaler.scale_pady(15),0))
        manage_theme_button.set("Manage Theme")
        manage_theme_button.update()

        manage_language = ctk.CTkComboBox(
            application_preferences_master,
            font=("Garamond",self.scaler.scale_font(25)),
            corner_radius=15,
            width=250,
            height=35,
            fg_color="#3b8ed0",
            cursor='hand2',
            command=lambda :feature_not_implemented(),
            text_color='white',
            border_color="#7393B3",
            button_color="#7393B3",
            state="readonly"
        )
        manage_language.pack(anchor="w",padx=(self.scaler.scale_padx(20),0),pady=(self.scaler.scale_pady(15),0))
        manage_language.set("Manage Language")
        manage_language.update()

    # ------------------------------------------ # 
    
    # Interface Viewer GUI Children...
        
    #--Header
        exit_button = ctk.CTkButton(
            interface_viewer_heading,
            text=" ",
            image=_normal_exit_icon,
            command=lambda:feature_not_implemented,
            width=self.scaler.scale_w(70),
            height=self.scaler.scale_h(70),
            fg_color="transparent",
            hover_color="#6495ED",
        )
        exit_button.pack(side="right",anchor='ne')  
        exit_button.bind("<Enter>",lambda e:focus_in_button(e,exit_button,_on_hover_exit_icon))
        exit_button.bind("<Leave>",lambda e:focus_out_button(e,exit_button,_normal_exit_icon))
        
        heading_profile_pic_IV = ctk.CTkLabel(
            interface_viewer_heading,
            text=" ",
            image=_default_profile_interface_viewer,
            compound='left',
        )
        heading_profile_pic_IV.pack(side='left',padx=0,pady=(0,0))

        username_IV = ctk.CTkLabel(
            interface_viewer_heading,
            text=f"{profile_data["Username"]}",
            text_color='white',
            font=("Garamond",self.scaler.scale_font(30))
        )
        username_IV.pack(side='top',anchor='w',padx=5,pady=(self.scaler.scale_pady(45),0))

        email_IV = ctk.CTkLabel(
            interface_viewer_heading,
            text=f"{profile_data["Email"]}",
            text_color="#D3D3D3",
            font=("Garamond",self.scaler.scale_font(27))
        )
        email_IV.pack(side='left',anchor='s',padx=0,pady=(2,self.scaler.scale_pady(10)))
    
    #---

    #--Body -- Left side

        title_label = ctk.CTkLabel(
            interface_viewer_left_side,
            text="Account Information",
            text_color='white',
            font=("Garamond",self.scaler.scale_font(40),"underline")
        )
        title_label.pack(side='top',anchor='w',pady=(self.scaler.scale_pady(30),0),padx=(self.scaler.scale_padx(20),0))

        id_label = ctk.CTkLabel(
            interface_viewer_left_side,
            text="Public id",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        id_label.pack(side='top',anchor='w',pady=(self.scaler.scale_pady(25),0),padx=(self.scaler.scale_padx(20),0))

        role_label = ctk.CTkLabel(
            interface_viewer_left_side,
            text="Role",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        role_label.pack(side='top',anchor='w',pady=(self.scaler.scale_pady(25),0),padx=(self.scaler.scale_padx(20),0))

        income_label = ctk.CTkLabel(
            interface_viewer_left_side,
            text="Income",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        income_label.pack(side='top',anchor='w',pady=(self.scaler.scale_pady(25),0),padx=(self.scaler.scale_padx(20),0))

        balance_label = ctk.CTkLabel(
            interface_viewer_left_side,
            text="Balance",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        balance_label.pack(side='top',anchor='w',pady=(self.scaler.scale_pady(25),0),padx=(self.scaler.scale_padx(20),0))

        joined_label = ctk.CTkLabel(
            interface_viewer_left_side,
            text="Joined",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        joined_label.pack(side='top',anchor='w',pady=(self.scaler.scale_pady(40),0),padx=(self.scaler.scale_padx(20),0))
        
    # -- -- 

    #--Body -- Right side 

        id_label_value = ctk.CTkLabel(
            interface_viewer_right_side,
            text=f"{profile_data["Id"]}",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        id_label_value.pack(side='top',anchor='w',pady=(self.scaler.scale_pady(95),0),padx=(self.scaler.scale_padx(10),0))

        role_label_value = ctk.CTkLabel(
            interface_viewer_right_side,
            text=f"{profile_data["Role"]}",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        role_label_value.pack(side='top',anchor='w',pady=(self.scaler.scale_pady(25),0),padx=(self.scaler.scale_padx(10),0))

        income_label_value = ctk.CTkLabel(
            interface_viewer_right_side,
            text=f"{profile_data["Income"]}",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        income_label_value.pack(side='top',anchor='w',pady=(self.scaler.scale_pady(25),0),padx=(self.scaler.scale_padx(10),0))

        balance_label_value = ctk.CTkLabel(
            interface_viewer_right_side,
            text=f"{profile_data["Balance"]}",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        balance_label_value.pack(side='top',anchor='w',pady=(self.scaler.scale_pady(25),0),padx=(self.scaler.scale_padx(10),0))

        joined_label_value = ctk.CTkLabel(
            interface_viewer_right_side,
            text=f"{profile_data["Joined"]}",
            font=("Garamond",self.scaler.scale_font(30)),
            text_color='white'
        )
        joined_label_value.pack(side='top',anchor='w',pady=(self.scaler.scale_pady(40),0),padx=(self.scaler.scale_padx(10),0))

        edit_profile_button = ctk.CTkButton(
            interface_viewer_right_side,
            text="Edit Profile",
            font=("Garamond",self.scaler.scale_font(35)),
            text_color='white',
            command=lambda:feature_not_implemented(),
            corner_radius=15,
            fg_color="#3b8ed0",
        )
        edit_profile_button.pack(side="top",anchor="e",padx=self.scaler.scale_padx(20),pady=(self.scaler.scale_pady(30),0))



    def ask_logout(self):
        """
        Function to raise message box to as user if they want to 
        log out of the application
        """
        response = messagebox.askyesno("Logout","Are you sure you want to log out of the application?")
        
        if response:
            self.backend.logout_user()