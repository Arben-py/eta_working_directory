
import customtkinter as ctk
from Utilities.responsive import Responsive
import threading
from tkinter import messagebox
from __widgets__._ctkdatepicker_ import CtkDatePicker
import sys
from Utilities.ETA_helpers import *
from Utilities.constants import LOGIN_SUCCESS,USER_NOT_FOUND,INCORRECT_DATA,EMAIL_DELIVERED,EMAIL_FAILED,INVALID_DATA_FORMAT,INVALID_ID,SIGN_UP_SUCCESS


ctk.deactivate_automatic_dpi_awareness = True

class ExpenseTrackerLogin:
      """
      Class to manage the login / sign up interface.
      """

      def __init__(self,master_window,__callback__,backend_sys,icon_manager) -> None:

            # Define class parameters 
            self.master_window = master_window 
            self.__callback__  = __callback__
            self.backend_sys = backend_sys

            self.scaler = None
            self.interface_window = None
            self.right_side_container = None

            # Durin runtime these parameters change to be a widget.
            # These widgets are used to disable the right side container frame radius 
            # in the corners specified in the names of these variables. Please do not change!!!
            self.top_right = None
            self.bottom_right = None


            self.__internal_interface_chache__ = { }

            # Interface containers 
            self.login_container = None
            self.forgot_password_container = None
            self.signup_container = None
            self.signup_role_container = None
            self.right_side_container_role_setup = None
            self.left_side_container_role_setup = None

            # User credential attributes 
            self.signet_username  = None
            self.signet_email = None
            self.signet_hashed_password = None
            self.signet_remeber_user = None
            self.adult_role_selected = None 
            self.child_role_selected = None

            # Icon and Image manager
            self.icon_manager = icon_manager
            

            self.initialise_main_window()

      def initialise_main_window(self):
            """
            Function to create the main window for login / signup system
            """
            # Create window. 
            self.interface_window = ctk.CTkToplevel(self.master_window)
            self.interface_window.title("Expense Tracker App | Log in / Sign up")

            # Define specifications
            self.scaler = Responsive(self.interface_window)
            scaled_Width = self.scaler.scale_w(1200)
            scaled_height = self.scaler.scale_h(749)

            self.interface_window.geometry(f"{scaled_Width}x{scaled_height}+{360}+{165}")
            self.interface_window.configure(fg_color="#FFFFFF")
            self.interface_window.resizable(False,False)

            # Add self.interface_window protocols and bitmap
            self.interface_window.wm_protocol("WM_DELETE_WINDOW",lambda:self._destroy())
            self.interface_window.iconbitmap(default=resource_path("assets\\App_icon\\Expense_icon.ico"))
            
            # Initialises images used in this interface
            self.icon_manager.authentification_images()

            # Decorative images
            _decoration_img = self.icon_manager.get_image("Authentification","Decoration") 
            _decoration_img.configure(size=(self.scaler.scale_w(300),self.scaler.scale_h(270)))

            _decoration_img_text = self.icon_manager.get_image("Authentification","Decoration text")
            _decoration_img_text.configure(size=(self.scaler.scale_w(320),self.scaler.scale_h(94)))

            
            self.right_side_container = ctk.CTkFrame(
                  self.interface_window,
                  fg_color="#0575E6",
                  corner_radius=24,
                  width=self.scaler.scale_w(650),
                  )
            self.right_side_container.pack(side="right",fill="y",)
            self.right_side_container.pack_propagate(False)


            text_in_left_side = ctk.CTkLabel(
                  self.interface_window,
                  text="",
                  image=_decoration_img_text
            )
            text_in_left_side.pack(side='top',pady=self.scaler.scale_pady(40))


            user_image_in_main_window = ctk.CTkLabel(
                  self.interface_window,
                  text='',
                  image=_decoration_img
            )
            user_image_in_main_window.pack(side="top",pady=(self.scaler.scale_pady(60),0))

            self.load_homepage_interface()

      def _destroy(self):
            """
            Function to destroy window manager and the main window of this system
            """
            self.interface_window.destroy()
            self.master_window.destroy()
            sys.exit()


      def load_homepage_interface(self): 
            """
            Function to create homepage interface
            """

            # Get the interface window ready to display homepage 
            self.interface_window.title("Expense Tracker App | Log in / Sign up")
            for widgets in self.right_side_container.winfo_children():
                  if widgets not in (self.top_right, self.bottom_right):
                        widgets.pack_forget() 
            
            self.top_right = ctk.CTkFrame(
                  self.right_side_container,
                  fg_color="#0575E6",
                  width=30,
                  height=30,
                  corner_radius=0
            )
            self.top_right.pack(anchor='ne',)

            self.bottom_right = ctk.CTkFrame(
                  self.right_side_container,
                  fg_color="#0575E6",
                  width=30,
                  height=30,
                  corner_radius=0
            )
            self.bottom_right.pack(side="bottom",anchor='se')

            title_1_right_container = ctk.CTkLabel(
                  self.right_side_container,
                  text="Manage your Expenses with ease.",
                  font=("Garamond",self.scaler.scale_font(40)),
                  text_color="black",
            )
            title_1_right_container.pack(pady=(20,0),side='top')

            title_2_right_container = ctk.CTkLabel(
                  self.right_side_container,
                  text="Join Expense Tracker.",
                  font=("Garamond",self.scaler.scale_font(40)),
                  text_color="black",
            )
            title_2_right_container.pack(side='top',pady=(7,0))

            log_in_button = ctk.CTkButton(
                  self.right_side_container,
                  text="Log in",
                  font=("Garamond",self.scaler.scale_font(42)),
                  text_color="#0575E6",
                  fg_color="#FFFFFF",
                  height=self.scaler.scale_h(82),
                  width=self.scaler.scale_w(380),
                  corner_radius=30,
                  hover_color="#B3D1FF",
                  cursor='hand2',
                  command=lambda:self.show_page("Log in",self.load_login_interface)
            )
            log_in_button.pack(side="top",pady=(self.scaler.scale_pady(130),self.scaler.scale_pady(102)))

            sign_up_button = ctk.CTkButton(
                  self.right_side_container,
                  text="Sign up",
                  font=("Garamond",self.scaler.scale_font(42)),
                  text_color="#0575E6",
                  fg_color="#FFFFFF",
                  height=self.scaler.scale_h(82),
                  width=self.scaler.scale_w(380),
                  corner_radius=30,
                  hover_color="#B3D1FF",
                  cursor='hand2',
                  command=lambda:self.show_page("Sign up",self.load_signup_interface)
            )
            sign_up_button.pack(side="top")

      
      def load_login_interface(self): 
            """
            Function to create login interface 
            """

            self.interface_window.title("Expense Tracker App | Log in ")

            # Defines variable for checkbox
            remember_me_checkbox_log_in_var = ctk.BooleanVar(value=False)


            self.login_container = ctk.CTkFrame(
                  self.right_side_container,
                  width=self.scaler.scale_w(450),
                  height=self.scaler.scale_h(460),
                  fg_color="#FFFFFF",
                  corner_radius=12
            )
            self.login_container.pack_propagate(False)


            log_in_container_title = ctk.CTkLabel(
                  self.login_container,
                  text="Welcome Back!",
                  font=("Fjord",self.scaler.scale_font(28)),
                  text_color="black",
            )
            log_in_container_title.pack(pady=self.scaler.scale_pady(25))

            username_entry_log_in = ctk.CTkEntry(
                  self.login_container,
                  corner_radius=30 ,
                  height=self.scaler.scale_h(50),
                  border_width=1,
                  border_color="#333333",
                  font=("Inter",self.scaler.scale_font(19)),
                  placeholder_text="👤  Enter name",
                  placeholder_text_color="#333333",
                  text_color="black",
                  fg_color="#FFFFFF"
            )
            username_entry_log_in.pack(padx=self.scaler.scale_padx(15),fill='x',pady=(0,self.scaler.scale_pady(38)))

            password_entry_log_in = ctk.CTkEntry(
                  self.login_container,
                  corner_radius=30 ,
                  height=self.scaler.scale_h(50),
                  border_width=1,
                  border_color="#333333",
                  show="*",
                  font=("Inter",self.scaler.scale_font(19)),
                  placeholder_text="🔒  Enter password",
                  placeholder_text_color="#333333",
                  text_color="black",
                  fg_color="#FFFFFF"
            )
            password_entry_log_in.pack(padx=self.scaler.scale_padx(15),fill='x')

            forgot_password_label = ctk.CTkLabel(
                  self.login_container,
                  text="Forgot Password?",
                  font=("Garamond", self.scaler.scale_font(19)),
                  text_color="#0575E6",
                  cursor="hand2",
            )
            forgot_password_label.pack(padx=self.scaler.scale_padx(36),anchor="w")
            forgot_password_label.bind("<Button-1>",lambda e:self.show_page("Forgot Password",self.load_forgot_password_interface))
            forgot_password_label.bind("<Enter>",lambda e: forgot_password_label.configure(text_color="#045CC0",font=("Garamond", self.scaler.scale_font(19), "underline")))
            forgot_password_label.bind("<Leave>",lambda e: forgot_password_label.configure(text_color="#0575E6",font=("Garamond", self.scaler.scale_font(19), "normal")))

            options_container = ctk.CTkFrame(
                  self.login_container,
                  fg_color="#FFFFFF",
                  height=self.scaler.scale_h(33)
            )
            options_container.pack(anchor="w",pady=(self.scaler.scale_pady(48),2),fill="x",padx=self.scaler.scale_padx(33))

            toggle_password_checkbox_log_in = ctk.CTkCheckBox(
                  options_container,
                  text="Show Password",
                  font=("Garamond",self.scaler.scale_font(19)),
                  text_color="#0575E6",
                  corner_radius=8,
                  border_width=1,
                  border_color="#0575E6",
                  checkmark_color="#32CD32",
                  fg_color="#ffffff",
                  command=lambda:toggle_password_entries(password_entry_log_in,None,toggle_password_checkbox_log_in)
            )
            toggle_password_checkbox_log_in.pack(padx=2,side="left")

            remember_me_checkbox_log_in = ctk.CTkCheckBox(
                  options_container,
                  text="Remember me?",
                  font=("Garamond",self.scaler.scale_font(19)),
                  text_color="#0575E6",
                  corner_radius=8,
                  border_width=1,
                  border_color="#0575E6",
                  checkmark_color="#32CD32",
                  fg_color="#ffffff",
                  variable=remember_me_checkbox_log_in_var,
            )
            remember_me_checkbox_log_in.pack(padx=2,side="right")

            
            log_in_button = ctk.CTkButton(
                  self.login_container,
                  text="Log in",
                  font=("Inter",self.scaler.scale_font(19)),
                  corner_radius=30,
                  height=self.scaler.scale_h(65),
                  text_color="#FFFFFF",
                  fg_color="#0575E6",
                  hover_color="#045CC0",
                  cursor="hand2",
                  command=lambda:self.check_login_data(username_entry_log_in,password_entry_log_in,remember_me_checkbox_log_in_var)
            )
            log_in_button.pack(fill='x',padx=self.scaler.scale_padx(15))

            back_to_main_page = ctk.CTkLabel(
                  self.login_container,
                  text="Return to Main Page",
                  font=("Garamond",self.scaler.scale_font(23)),
                  text_color="#0575E6",
                  cursor="hand2"
            )
            back_to_main_page.pack()
            back_to_main_page.bind("<Button-1>",lambda e:self.show_page("Homepage",self.load_homepage_interface))
            back_to_main_page.bind("<Enter>",lambda e: back_to_main_page.configure(text_color="#045CC0",font=("Garamond", self.scaler.scale_font(23), "underline")))
            back_to_main_page.bind("<Leave>",lambda e: back_to_main_page.configure(text_color="#0575E6",font=("Garamond", self.scaler.scale_font(23), "normal")))


            username_entry_log_in.bind("<Down>", lambda e: handle_arrow_key_event(e, password_entry_log_in))  
            username_entry_log_in.bind("<Up>", lambda e: handle_arrow_key_event(e, password_entry_log_in))  
            password_entry_log_in.bind("<Down>", lambda e: handle_arrow_key_event(e, username_entry_log_in))  
            password_entry_log_in.bind("<Up>", lambda e: handle_arrow_key_event(e, username_entry_log_in))  

      def load_signup_interface(self):
            """
            Function to create sign up interface
            """

            self.interface_window.title("Expense Tracker App | Sign Up ")
            
            self.signup_container = ctk.CTkFrame(
                  self.right_side_container,
                  height=self.scaler.scale_h(560),
                  width=self.scaler.scale_w(470),
                  fg_color="#FFFFFF",
                  corner_radius=12
                  )
            self.signup_container.pack_propagate(False)

            sign_up_title = ctk.CTkLabel(
                  self.signup_container,
                  text="Join Expense Tracker.",
                  font=("Fjord",self.scaler.scale_font(30)),
                  text_color="black"
                  )
            sign_up_title.pack(pady=self.scaler.scale_pady(28))

            username_entry_sign_up = ctk.CTkEntry(
                  self.signup_container,
                  corner_radius=30 ,
                  height=self.scaler.scale_h(50),
                  border_width=1,
                  border_color="#333333",
                  font=("Inter",self.scaler.scale_font(19)),
                  placeholder_text="👤  Enter name",
                  placeholder_text_color="#333333",
                  text_color="black",
                  fg_color="#FFFFFF"
            )
            username_entry_sign_up.pack(padx=self.scaler.scale_padx(15),fill='x',pady=(0,27))

            email_entry_sign_up = ctk.CTkEntry(
                  self.signup_container,
                  corner_radius=30 ,
                  height=self.scaler.scale_h(50),
                  border_width=1,
                  border_color="#333333",
                  font=("Inter",self.scaler.scale_font(19)),
                  placeholder_text="📨  Enter email",
                  placeholder_text_color="#333333",
                  text_color="black",
                  fg_color="#FFFFFF"
            )
            email_entry_sign_up.pack(padx=self.scaler.scale_padx(15),fill='x',pady=(0,27))

            password_entry_sign_up = ctk.CTkEntry(
                  self.signup_container,
                  corner_radius=30 ,
                  height=self.scaler.scale_h(50),
                  border_width=1,
                  border_color="#333333",
                  show='*',
                  font=("Inter",self.scaler.scale_font(19)),
                  placeholder_text="🔒  Enter password",
                  placeholder_text_color="#333333",
                  text_color="black",
                  fg_color="#FFFFFF"
            )
            password_entry_sign_up.pack(padx=self.scaler.scale_padx(15),fill='x',pady=(0,self.scaler.scale_pady(32)))

            confirm_password_entry = ctk.CTkEntry(
                  self.signup_container,
                  corner_radius=30 ,
                  height=self.scaler.scale_h(50),
                  border_width=1,
                  border_color="#333333",
                  show='*',
                  font=("Inter",self.scaler.scale_font(19)),
                  placeholder_text="🔒  Confirm password",
                  placeholder_text_color="#333333",
                  text_color="black",
                  fg_color="#FFFFFF"
            )
            confirm_password_entry.pack(padx=self.scaler.scale_padx(15),fill='x')

            toggle_password_checkbox_sign_up = ctk.CTkCheckBox(
                  self.signup_container,
                  text="Show Password",
                  font=("Garamond",self.scaler.scale_font(19)),
                  text_color="#0575E6",
                  corner_radius=8,
                  border_width=1,
                  border_color="#0575E6",
                  checkmark_color="#32CD32",
                  fg_color="#FFFFFF",
                  command=lambda:toggle_password_entries(password_entry_sign_up,confirm_password_entry,toggle_password_checkbox_sign_up)
            )
            toggle_password_checkbox_sign_up.pack(padx=self.scaler.scale_padx(37),anchor="w",pady=(self.scaler.scale_pady(50),2))

            sign_up_button = ctk.CTkButton(
                  self.signup_container,
                  text="Continue to Role Setup",
                  font=("Inter",self.scaler.scale_font(19)),
                  corner_radius=30,
                  height=self.scaler.scale_h(65),
                  text_color="#FFFFFF",
                  fg_color="#0575E6",
                  hover_color="#045CC0",
                  cursor="hand2",
                  command=lambda:self.check_signup_data(
                        username_entry_sign_up,
                        password_entry_sign_up,
                        confirm_password_entry,
                        email_entry_sign_up)
            
            )
            sign_up_button.pack(fill='x',padx=self.scaler.scale_padx(15))

            back_to_main_page = ctk.CTkLabel(
                  self.signup_container,
                  text="Return to Main Page",
                  font=("Garamond",self.scaler.scale_font(23)),
                  text_color="#0575E6",
                  cursor="hand2"
            )
            back_to_main_page.pack()
            back_to_main_page.bind("<Button-1>",lambda e:self.show_page("Homepage",self.load_homepage_interface))
            back_to_main_page.bind("<Enter>",lambda e: back_to_main_page.configure(text_color="#045CC0",font=("Garamond", self.scaler.scale_font(23), "underline")))
            back_to_main_page.bind("<Leave>",lambda e: back_to_main_page.configure(text_color="#0575E6",font=("Garamond", self.scaler.scale_font(23), "normal")))

            username_entry_sign_up.bind("<Down>",lambda e:handle_arrow_key_event(e,email_entry_sign_up))
            username_entry_sign_up.bind("<Up>",lambda e:handle_arrow_key_event(e,confirm_password_entry))

            email_entry_sign_up.bind("<Down>",lambda e:handle_arrow_key_event(e,password_entry_sign_up))
            email_entry_sign_up.bind("<Up>",lambda e:handle_arrow_key_event(e,username_entry_sign_up))

            password_entry_sign_up.bind("<Down>", lambda e:handle_arrow_key_event(e,confirm_password_entry))
            password_entry_sign_up.bind("<Up>",lambda e:handle_arrow_key_event(e,email_entry_sign_up))

            confirm_password_entry.bind("<Down>",lambda e:handle_arrow_key_event(e,username_entry_sign_up))
            confirm_password_entry.bind("<Up>",lambda e:handle_arrow_key_event(e,password_entry_sign_up))

      def load_signup_role_setup(self):
            """
            Function to create signup role configuration interface.
            Adult users enter income and balace 

            child users enter their birthday and the id of parent or guardian account.
            """

            self.interface_window.title("Expense Tracker App | Sign Up / Role Setup")

            # Define variables for checkboxes
            child_checkbox_value = ctk.IntVar()
            adult_checkbox_value = ctk.IntVar()
            remember_me_checkbox_value = ctk.BooleanVar(value=False)

            # Commands checkboxes when child role is selected
            def _toggle_child_checkbox_value():
                  if child_checkbox_value.get() == 1:
                        adult_checkbox_value.set(0)
                        feature_not_implemented()

                        # This function will be used later on the update after the GUI interface for 
                        # the child role is implemented

                        # sign_up_button.configure(command=lambda:check_Sign_up_data_2(
                        #                  child_checkbox_value=child_checkbox_value,parent_id_entry=parent_id_entry,
                        #                  age_entry=age_entry,remember_me_checkbox=remember_me_checkbox_value,username=username,email=email,hashed_pass=hashed_pass
                        #                                                          ))


            # Commands checkboxes when adult role is selected
            def _toggle_adult_checkbox_value():
                  if adult_checkbox_value.get() == 1:
                        self.adult_role_selected = adult_checkbox_value.get()
                        child_checkbox_value.set(0)

                  _update_widgets_on_role()


            def _update_widgets_on_role():
                  
                  # At the moment not used but implemented for future versions.
                  if child_checkbox_value.get() == 1:
                        role_selection_label.configure(text="Role: Child")
                        role_selection_label.update_idletasks()
                        for frame in [self.right_side_container_role_setup,self.left_side_container_role_setup]:
                              for widget in frame.winfo_children():
                                    widget.destroy()
                        #child_widgets_role()

                  

                  elif adult_checkbox_value.get() == 1:
                        role_selection_label.configure(text="Role: Adult")
                        role_selection_label.update_idletasks()
                        for frame in [self.right_side_container_role_setup,self.left_side_container_role_setup]:
                              for widget in frame.winfo_children():
                                    widget.destroy()
                        
                        self.__adult_widgets_role__(sign_up_button,remember_me_checkbox_value)

                  else: 
                        role_selection_label.configure(text="Role: ")
                        role_selection_label.update_idletasks()
                        for frame in [self.right_side_container_role_setup,self.left_side_container_role_setup]:
                              for widget in frame.winfo_children():
                                    widget.destroy()


            self.signup_role_container = ctk.CTkFrame(
                        self.right_side_container,
                        height=520,
                        width=430,
                        fg_color="#FFFFFF",
                        corner_radius=12
                  )
            self.signup_role_container.pack_propagate(False)

            sign_up_title_2 = ctk.CTkLabel(
                  self.signup_role_container,
                  text="Account Details",
                  font=("Fjord",25),
                  text_color="black"
                  )
            sign_up_title_2.pack(pady=(25,10))

            role_selection_label = ctk.CTkLabel(
                  self.signup_role_container,
                  text="Role:",
                  font=("Garamond",22),
                  text_color="black"
            )
            role_selection_label.pack(anchor="w",padx=13,side='top')

            role_container = ctk.CTkFrame(
                        self.signup_role_container,
                        fg_color="#FFFFFF",
                        height=30
                  )
            role_container.pack(anchor="w",fill="x",padx=20,pady=20)


            adult_checkbox = ctk.CTkCheckBox(
                  role_container,
                  text="Adult",
                  font=("Garamond",20),
                  text_color="#0575E6",
                  corner_radius=8,
                  border_width=1,
                  border_color="#0575E6",
                  checkmark_color="#32CD32",
                  fg_color="#FFFFFF",
                  checkbox_height=22,
                  checkbox_width=22,
                  variable=adult_checkbox_value,
                  command=_toggle_adult_checkbox_value
            )
            adult_checkbox.pack(side='left',padx=(45,0))

            child_checkbox = ctk.CTkCheckBox(
                  role_container,
                  text="Child",
                  font=("Garamond",20),
                  text_color="#0575E6",
                  corner_radius=8,
                  border_width=1,
                  border_color="#0575E6",
                  checkmark_color="#32CD32",
                  fg_color="#FFFFFF",
                  checkbox_height=22,
                  checkbox_width=22,
                  variable=child_checkbox_value,
                  command=_toggle_child_checkbox_value
            )
            child_checkbox.pack(side='right',padx=(45,0))

            back_to_main_page = ctk.CTkLabel(
                        self.signup_role_container,
                        text="Return to Main Form",
                        font=("Garamond",20),
                        text_color="#0575E6",
                        cursor="hand2"
                  )
            back_to_main_page.pack(side='bottom',pady=(0,15))
            back_to_main_page.bind("<Button-1>",lambda e:self.show_page("Sign up",self.load_signup_interface))
            back_to_main_page.bind("<Enter>",lambda e: back_to_main_page.configure(text_color="#045CC0",font=("Garamond", 20, "underline")))
            back_to_main_page.bind("<Leave>",lambda e: back_to_main_page.configure(text_color="#0575E6",font=("Garamond", 20, "normal")))

            sign_up_button = ctk.CTkButton(
                        self.signup_role_container,
                        text="Sign up",
                        font=("Inter",16),
                        corner_radius=30,
                        height=60,
                        text_color="#FFFFFF",
                        fg_color="#0575E6",
                        hover_color="#045CC0",
                        cursor="hand2",
                        command=lambda:None
                  )
            sign_up_button.pack(side='bottom',padx=13,fill='x')

            remember_me_checkbox_sign_up = ctk.CTkCheckBox(
                        self.signup_role_container,
                        text="Remember me?",
                        font=("Garamond",16),
                        text_color="#0575E6",
                        corner_radius=8,
                        border_width=1,
                        border_color="#0575E6",
                        checkmark_color="#32CD32",
                        fg_color="#FFFFFF",
                        variable=remember_me_checkbox_value
                  )
            remember_me_checkbox_sign_up.pack(side='bottom',padx=33,pady=2,anchor='w')

            self.right_side_container_role_setup = ctk.CTkFrame(
                  self.signup_role_container,
                  corner_radius=0,
                  fg_color="#FFFFFF",
                  width=160                 
            )
            self.right_side_container_role_setup.pack(side='right',anchor="ne",padx=(0,13),pady=(30,0))
            self.right_side_container_role_setup.pack_propagate(False)

            self.left_side_container_role_setup = ctk.CTkFrame(
                  self.signup_role_container,
                  corner_radius=0,
                  fg_color="#FFFFFF",
                  width=240                
            )
            self.left_side_container_role_setup.pack(anchor='w',padx=(13,0),pady=(30,0))
            self.left_side_container_role_setup.pack_propagate(False)

      def __adult_widgets_role__(self,signup_button,remember_checkbox):
            """
            Function to update the role setup interface. 

            Role selected = Adult 

            """

            Income_entry = ctk.CTkEntry(
                  self.left_side_container_role_setup,
                  corner_radius=30 ,
                  height=46,
                  border_width=1,
                  border_color="#333333",
                  font=("Inter",16),
                  placeholder_text="📈  Enter Income",
                  placeholder_text_color="#333333",
                  text_color="black",
                  fg_color="#FFFFFF",
            )
            Income_entry.pack(anchor='w',fill='x',pady=(10,30),padx=(0,10))

            income_currency = ctk.CTkComboBox(
                  self.right_side_container_role_setup,
                  corner_radius=30 ,
                  height=46,
                  border_width=1,
                  border_color="#333333",
                  font=("Inter Medium",15),
                  values=["USD", "EUR", "AL"],
                  text_color="black",
                  fg_color="#FFFFFF",
                  dropdown_fg_color="#0575E6",
                  button_color="#0575E6",
                  button_hover_color="#045CC0",
                  dropdown_font=("Garamond",15,),
                  dropdown_text_color='#ffffff',
                  dropdown_hover_color="#045CC0",
                  state='readonly',
                  cursor='hand2'
                  )
            income_currency.pack(anchor='w',fill='x',pady=(10,30))
            income_currency.set("€ Currency")

            balance_entry = ctk.CTkEntry(
                  self.left_side_container_role_setup,
                  corner_radius=30 ,
                  height=46,
                  border_width=1,
                  border_color="#333333",
                  font=("Inter",16),
                  placeholder_text="🏦  Enter Balance",
                  placeholder_text_color="#333333",
                  text_color="black",
                  fg_color="#FFFFFF",
            )
            balance_entry.pack(anchor='w',fill='x',pady=(10,0),padx=(0,10))

            balance_currency = ctk.CTkComboBox(
                  self.right_side_container_role_setup,
                  corner_radius=30 ,
                  height=46,
                  border_width=1,
                  border_color="#333333",
                  font=("Inter Medium",15),
                  values=["USD", "EUR", "AL"],
                  text_color="black",
                  fg_color="#FFFFFF",
                  dropdown_fg_color="#0575E6",
                  button_color="#0575E6",
                  button_hover_color="#045CC0",
                  dropdown_font=("Garamond",15,),
                  dropdown_text_color='#ffffff',
                  dropdown_hover_color="#045CC0",
                  state='readonly',
                  cursor='hand2'
                  )
            balance_currency.pack(anchor='w',fill='x',pady=(10,0))
            balance_currency.set("€ Currency")

            Income_entry.bind("<Down>",lambda e:handle_arrow_key_event(e,balance_entry))
            Income_entry.bind("<Up>",lambda e:handle_arrow_key_event(e,balance_entry))

            balance_entry.bind("<Down>",lambda e:handle_arrow_key_event(e,Income_entry))
            balance_entry.bind("<Up>",lambda e:handle_arrow_key_event(e,Income_entry))

         
            
            #-Configure the button to set up for the working interface
            signup_button.configure(command=lambda:self.check_signup_data_role_config(
                                          # Role 
                                          adult_checkbox_value=self.adult_role_selected,
                                          # Income
                                          income_entry=Income_entry,
                                          # Income currency
                                          income_currency=income_currency,
                                          # Balance
                                          balance_entry=balance_entry,
                                          # Balance currency
                                          balance_currency=balance_currency,
                                          # Remeber user
                                          remember_me=remember_checkbox,
                                          # Username
                                          username=self.signet_username,
                                          # Email
                                          email=self.signet_email,
                                          # Hashed pass...
                                          hashed_pass=self.signet_hashed_password
                                                                              ))

            self.left_side_container_role_setup.update()
            self.right_side_container_role_setup.update()

      def __child_widgets_role__(self):
            """
            Function to update the role setup interface

            Role = Child
            """
            parent_id_entry = ctk.CTkEntry(
                  self.left_side_container_role_setup,
                  corner_radius=30 ,
                  height=46,
                  border_width=1,
                  border_color="#333333",
                  font=("Inter",16),
                  placeholder_text="ⓘ  Enter Adult ID",
                  placeholder_text_color="#333333",
                  text_color="black",
                  fg_color="#FFFFFF",
                  )
            parent_id_entry.pack(anchor='w',fill='x',pady=(10,30))


            age_entry = CtkDatePicker(
                  self.left_side_container_role_setup,
                  corner_radius=30 ,
                  height=46,
                  border_width=1,
                  border_color="#333333",
                  font=("Inter",16),
                  text_color="black",
                  fg_color="#FFFFFF",
                  state="readonly"
                  )
            age_entry.set("📅  Enter Birthday")
            age_entry.pack(anchor='w',fill='x',pady=(10,0))

            parent_id_entry.bind("<Down>",lambda e:handle_arrow_key_event(e,age_entry))
            parent_id_entry.bind("<Up>",lambda e:handle_arrow_key_event(e,age_entry))

            age_entry.bind("<Down>",lambda e:handle_arrow_key_event(e,parent_id_entry))
            age_entry.bind("<Up>",lambda e:handle_arrow_key_event(e,parent_id_entry))

      def check_login_data(self,
                        username_entry_login:ctk.CTkEntry,
                        password_entry_login:ctk.CTkEntry,
                        remember_me_bool:ctk.BooleanVar
                        ):
      
            username = username_entry_login.get()
            password = password_entry_login.get()
            remember_user = remember_me_bool.get()

            if not username:
                  messagebox.showerror("Error","Please enter a username!")
                  return

            if username.isspace():
                  messagebox.showerror("Error","Username must include at least one letter!")
                  username_entry_login.delete(0,ctk.END)
                  return
            
            if password.isspace():
                  messagebox.showerror("Error","Passwords cannot contain spaces!")
                  password_entry_login.delete(0,ctk.END)
                  return

            if not password:
                  messagebox.showerror("Erorr","Please enter a password")
                  return
            
            #  _data = {
            #        "User ID":data["User ID"],
            #        "Response Code":LOGIN_SUCCESS
            #    }

            
            response = self.backend_sys.log_user_into_account(username,password,remember_user)

            if isinstance(response,dict):
                  if response["Response Code"] == LOGIN_SUCCESS:
                        self.interface_window.withdraw()
                        self.__callback__(response["User ID"])
                  

            if response == LOGIN_SUCCESS:
                  self.interface_window.withdraw()
                  self.__callback__()                  

            if response == INCORRECT_DATA:
                  messagebox.showerror("Error", "Incorrect Username or Password")
                  username_entry_login.delete(0,ctk.END)
                  password_entry_login.delete(0,ctk.END)

            if response == USER_NOT_FOUND:
                  messagebox.showerror("Error", "User not Found!")
                  username_entry_login.delete(0,ctk.END)
                  password_entry_login.delete(0,ctk.END)

      def check_signup_data(self,
                        username_entry_signup:ctk.CTkEntry,
                        password_entry_signup:ctk.CTkEntry,
                        confirm_password_entry:ctk.CTkEntry,
                        email_entry_signup:ctk.CTkEntry
            ):
      
      

            username = username_entry_signup.get()
            password = password_entry_signup.get()
            confirmd_password = confirm_password_entry.get()
            email = email_entry_signup.get()

                  
            if not username:
                  messagebox.showerror("Error", "Username cannot be empty!")
                  return
                  
            if username.isspace():
                  messagebox.showerror("Error","Username must include at least one letter!")
                  return
                  
            if not email:
                  messagebox.showerror("Error", "Please enter an Email!")
                  return
                  
            if not self.backend_sys.is_valid_email(email):
                  messagebox.showerror("Error", "Invalid email format! Please provide a valid Email.")
                  return
                  
            if self.backend_sys.Search_email(email):
                  messagebox.showerror("Error","The email providet has been used on another account. Please use another!")
                  email_entry_signup.delete(0,ctk.END)
                  return
                  
            if password.isspace() or " " in password:
                  messagebox.showerror("Error","Passwords cannot contain spaces!")
                  password_entry_signup.delete(0,ctk.END)
                  return

            if not password:
                  messagebox.showerror("Error","Please enter a Password!")
                  return
                  
            if len(password) < 8:
                  messagebox.showerror("Error", "Password must be at least 8 characters long!")
                  return

            if password != confirmd_password:
                  messagebox.showerror("Error", "Passwords do not match! Please rewrite the password.")
                  confirm_password_entry.delete(0,ctk.END)
                  return
            
            hashed_pass = self.backend_sys.hash_password(password)

            # Define as class parameters to access them later.
            self.signet_username = username
            self.signet_email = email 
            self.signet_hashed_password = hashed_pass


            self.show_page("Sign up Role Selection",self.load_signup_role_setup)

      def check_signup_data_role_config(self,
                  
                  # Adult specific requirements
                        adult_checkbox_value:Optional[ctk.IntVar],
                        income_entry:ctk.CTkEntry,
                        income_currency:ctk.CTkEntry,
                        balance_entry:ctk.CTkEntry,
                        balance_currency:ctk.CTkEntry,
                        remember_me:ctk.BooleanVar,

                  # Basic requirements
                        username=str,
                        email=str,
                        hashed_pass=bytes,

                  # Defined as none for child role. Not implemented yet 
                        child_checkbox_value:Optional[ctk.IntVar] = None,
                        parent_id_entry:Optional[ctk.CTkEntry] = None,
                        age_entry:Optional[ctk.CTkEntry] = None
                        ):
            """
            Function to validate the user sign up from.
            """



            if child_checkbox_value is not None:
                  if child_checkbox_value.get() == 1:
                        role = "Child"
                        parent_id = parent_id_entry.get()
                        birthday = age_entry.get()

                        if not parent_id:
                              messagebox.showerror("Error","Parent ID is required!")
                              return
                              
                        if parent_id.isspace() or " " in parent_id:
                              messagebox.showerror("Error","Parent ID cannot contain spaces!")
                              return
                              
                        if not birthday:
                              messagebox.showerror("Error","Birthday is required!")
                              return
                              
                        if birthday.isspace() or " " in birthday:
                              messagebox.showerror("Error","Birthday cannot contain spaces!")
                              return
                        
                        response = self.backend_sys.sign_user_into_account(parent_id=parent_id,birthday=birthday,role=role,
                                                                                    balance_currency=balance_currency,
                                                                                    username=username,email=email,hashed_pass=hashed_pass)
                        if response == INVALID_ID:
                              messagebox.showerror("Error","ID must be number!")
                              parent_id_entry.delete(0,ctk.END)

                        elif response == INVALID_DATA_FORMAT:
                              messagebox.showerror("Error", "Invalid Birthday format! Use YYYY-MM-DD.")
                              age_entry.delete(0,ctk.END)
      
            elif adult_checkbox_value is not None:
                  if adult_checkbox_value == 1:
                        role = "Adult"
                              
                        income = income_entry.get()
                        currency_of_income = income_currency.get()
                        starting_balance = balance_entry.get()
                        currency_of_balance = balance_currency.get()

                        if not income:
                              messagebox.showerror("Error","Income is required!")
                              return
                              
                        if currency_of_income == "€ Currency":
                              messagebox.showerror("Error","Income Currency is required!")
                              return
                              
                        if income.isspace() or " " in income:
                              messagebox.showerror("Error","Income cannot contain spaces!")
                              income_entry.delete(0,ctk.END)
                              return
                              
                        if not starting_balance:
                              messagebox.showerror("Error","Balance is required!")
                              return
                              
                        if currency_of_balance == "€ Currency":
                              messagebox.showerror("Error","Balance Currency is required")
                              return
                              
                        if starting_balance.isspace() or " " in starting_balance:
                              messagebox.showerror("Error","Balance cannot contain spaces!")
                              balance_entry.delete(0,ctk.END)
                              return
                        
                        remember_bool = remember_me.get()

                        response = self.backend_sys.sign_user_into_account(
                                                                        income=income,
                                                                        currency_of_income=currency_of_income,
                                                                        starting_balance=starting_balance,
                                                                        balance_currency=currency_of_balance,
                                                                        username=username,
                                                                        email=email,
                                                                        hashed_pass=hashed_pass,
                                                                        role=role,
                                                                        remember_bool=remember_bool
                                                                        )
                        # data = {
                        #      "User ID":user_id,
                        #      "Response code":SIGN_UP_SUCCESS
                        # }

                        if isinstance(response,dict):
                              if response["Response code"] == SIGN_UP_SUCCESS:
                                    self.interface_window.withdraw()
                                    self.__callback__(response["User ID"])

                        if response["Response code"] == INVALID_DATA_FORMAT:
                              messagebox.showerror("Error", "Income and Balance must be numbers!")
                              income_entry.delete(0,ctk.END)
                              balance_entry.delete(0,ctk.END)

                  else:
                        messagebox.showerror("Error","Please Choose Account Role!")
                        return

      def check_forgot_password_data(self,
                  username_entry,
                  email_entry
                  ):
            username = username_entry.get()
            email = email_entry.get()

            if not username:
                  messagebox.showerror("Error", "Please enter username to recover account!")
                  return

            if username.isspace():
                  messagebox.showerror("Error", "Username must include at least one letter!")
                  return

            if not email:
                  messagebox.showerror("Error", "Please enter the email to recover account!")
                  return

            if not self.backend_sys.is_valid_email(email):
                  messagebox.showerror("Error", "Invalid email format!")
                  return

            email_in_database = self.backend_sys.Search_email(username)
            
            if not email_in_database:
                  messagebox.showerror("Error", "User not found with this username.")
                  return

            if email != email_in_database[0]:
                  messagebox.showerror("Error", "The email does not match with the username given.")
                  return

            data_for_backend = {"username": username}
            exe_code =  self.backend_sys.send_recovery_email(data_for_backend)

            if exe_code == EMAIL_DELIVERED:
                  username_entry.delete(0, ctk.END)
                  email_entry.delete(0,ctk.END)
                  self.interface_window.after(150,self.show_page("Log in",self.load_login_interface))

            if exe_code == EMAIL_FAILED:
                  print("Failed to send recovery email!")



      def load_forgot_password_interface(self):
            """
            Function to create forgot password interface
            """
            
            self.interface_window.title("Expense Tracker App | Log in / Forgot Password ")

            self.forgot_password_container = ctk.CTkFrame(
                  self.right_side_container,
                  width=self.scaler.scale_w(450),
                  height=self.scaler.scale_h(460),
                  fg_color="#FFFFFF",
                  corner_radius=12
                  )
            self.forgot_password_container.pack_propagate(False)

            forgot_password_container_title = ctk.CTkLabel(
                  self.forgot_password_container,
                  text="Reset Password.",
                  font=("Fjord",self.scaler.scale_font(28)),
                  text_color="black",
                  )
            forgot_password_container_title.pack(pady=self.scaler.scale_pady(25))

            username_entry_forgot_pass = ctk.CTkEntry(
                  self.forgot_password_container,
                  corner_radius=30 ,
                  height=self.scaler.scale_h(50),
                  border_width=1,
                  border_color="#333333",
                  font=("Inter",self.scaler.scale_font(19)),
                  placeholder_text="👤  Enter name",
                  placeholder_text_color="#333333",
                  text_color="black",
                  fg_color="#FFFFFF"
                  )
            username_entry_forgot_pass.pack(padx=self.scaler.scale_padx(15),fill='x',pady=(self.scaler.scale_pady(23),self.scaler.scale_pady(38)))

            email_entry_forgot_pass = ctk.CTkEntry(
                  self.forgot_password_container,
                  corner_radius=30 ,
                  height=self.scaler.scale_h(50),
                  border_width=1,
                  border_color="#333333",
                  font=("Inter",self.scaler.scale_font(19)),
                  placeholder_text="📨  Enter email",
                  placeholder_text_color="#333333",
                  text_color="black",
                  fg_color="#FFFFFF"
                  )
            email_entry_forgot_pass.pack(padx=self.scaler.scale_padx(15),fill='x',pady=(self.scaler.scale_pady(23),0))

            back_to_main_page = ctk.CTkLabel(
                  self.forgot_password_container,
                  text="Return to Log in",
                  font=("Garamond",self.scaler.scale_font(23)),
                  text_color="#0575E6",
                  cursor="hand2"
                  )
            back_to_main_page.pack(pady=(self.scaler.scale_pady(12),self.scaler.scale_pady(23)),side='bottom')
            back_to_main_page.bind("<Button-1>",lambda e:self.show_page("Log in",self.load_login_interface))
            back_to_main_page.bind("<Enter>",lambda e: back_to_main_page.configure(text_color="#045CC0",font=("Garamond", self.scaler.scale_font(23), "underline")))
            back_to_main_page.bind("<Leave>",lambda e: back_to_main_page.configure(text_color="#0575E6",font=("Garamond", self.scaler.scale_font(23), "normal")))


            log_in_button = ctk.CTkButton(
                  self.forgot_password_container,
                  text="Send Reset Link",
                  font=("Inter",self.scaler.scale_font(19)),
                  corner_radius=30,
                  height=self.scaler.scale_h(65),
                  text_color="#FFFFFF",
                  fg_color="#0575E6",
                  hover_color="#045CC0",
                  cursor="hand2",
                  command=lambda:self.check_forgot_password_data(username_entry_forgot_pass,email_entry_forgot_pass)
                  )
            log_in_button.pack(fill='x',padx=self.scaler.scale_padx(15),side='bottom')

            username_entry_forgot_pass.bind("<Down>",lambda e:handle_arrow_key_event(e,email_entry_forgot_pass))
            username_entry_forgot_pass.bind("<Up>",lambda e:handle_arrow_key_event(e,email_entry_forgot_pass))

            email_entry_forgot_pass.bind("<Down>",lambda e:handle_arrow_key_event(e,username_entry_forgot_pass))
            email_entry_forgot_pass.bind("<Up>",lambda e:handle_arrow_key_event(e,username_entry_forgot_pass))

      def show_page(self,called_interface, builder_func):
            """Display a page by name, showing a loading label while it builds."""

            for widgets in self.right_side_container.winfo_children():
                  if widgets not in (self.top_right, self.bottom_right):
                        widgets.pack_forget()      

            loading_label = ctk.CTkLabel(
                  self.right_side_container,
                  text=f"Loading {called_interface}",
                  text_color="#ffffff",
                  font=("Fjord", self.scaler.scale_font(25))
            )
            loading_label.pack(expand=True)
            

            self.interface_window.after(200, lambda: self.start_thread(called_interface, builder_func, loading_label))


      def start_thread(self,called_interface, builder_func, loading_label):
            """
            Calls function thread. calls chache function to proceed the chaching without 
            slowing the UI.
            """
            threading.Thread(
                  target=lambda: self.cache_page(called_interface, builder_func, loading_label),
                  daemon=True
            ).start()

      
      def cache_page(self,called_interface, builder_func, loading_label):
            """Worker thread: builds the interface if needed, then cached  it."""

            if called_interface not in self.__internal_interface_chache__:
                  if called_interface == "Homepage":
                        pass  
                  else:
                        self.interface_window.after(150, builder_func)

                  self.__internal_interface_chache__[called_interface] = True
            self.interface_window.after(200, lambda: self._display_page(called_interface, loading_label))


      def _display_page(self,called_interface, loading_label):
            """Hide loader and show cached interface."""

            loading_label.pack_forget()

            if called_interface == "Homepage":
                  threading.Thread(target=self.load_homepage_interface(),daemon=True).start()

            elif called_interface == "Log in":
                  self.interface_window.title("Expense Tracker App | Log in ")
                  self.login_container.pack(expand=True)

            elif called_interface == "Sign up":
                  self.interface_window.title("Expense Tracker App | Sign Up ")
                  self.signup_container.pack(expand=True)
            
            elif called_interface == "Forgot Password":
                  self.interface_window.title("Expense Tracker App | Log in / Forgot Password ")
                  self.forgot_password_container.pack(expand=True)
            
            elif called_interface == "Sign up Role Selection":
                  self.interface_window.title("Expense Tracker App | Sign Up / Role Setup")
                  self.signup_role_container.pack(expand=True)
