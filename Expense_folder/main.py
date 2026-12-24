
    # ============================================================
    # Expense Tracker — Application Entry Point
    # Developed by: Arben Bajrami
    #
    # This script manages the application's startup process and
    # determines which interface or subsystem should be launched.
    #
    # Development Note:
    # This application was built as a learning project alongside
    # the developer's ongoing study of Python and software development.
    # Some implementation decisions reflect the project's current
    # stage of development and may be revised in future versions.
    #
    # If you are reviewing this code, please consider its intended
    # purpose, current scope, and development context. Constructive
    # criticism is welcome, as the goal is to learn, improve, and
    # build a more reliable application over time.
    #
    # Version: 1.0 Alpha
    # ============================================================



from tkinter import messagebox
import Splash.splash as splash
import Login.Expense_Tracker_Authentification_UI as login_ui
import App_interfaces.Expense_Tracker_App as main_app
import App_interfaces.Expense_Tracker_App_Backend as backend
from Utilities.icons import IconManager
import tkinter as tk
import os
import sys
from Utilities.ETA_helpers import resource_path,safe_execute
from Utilities.constants import ERROR_ALREADY_EXISTS
from Database import __init__db as database
import ctypes
import time


base = os.path.dirname(os.path.dirname(sys.executable))
base_path = os.path.dirname(os.path.abspath(__file__))

session_file = os.path.join(
    base_path,
    "Expense_Tracker_session_file.json"
)

#-Create Mutex object to track application instances 

MUTEX_NAME = "Global\\ExpenseTracker_SingleInstance"

kernel32 = ctypes.windll.kernel32

mutex = kernel32.CreateMutexW(
    None,
    True,
    MUTEX_NAME
)


class Window_Manager:
    def __init__(self) -> None:
        """
        Window manager class allowing the software to manage wich 
        window of the application will open.    
        
        """
        self.managing_window = tk.Tk()
        self.managing_window.withdraw()
        self.managing_window.title("Expense Tracker Application")
        self.managing_window.iconbitmap(default=resource_path("assets\\App_icon\\Expense_icon.ico"))
        self._backend_sys_ = None

        # Interfaces 
        self.login_interface = None
        self.main_app_interface = None

        # Icon manager
        self.icon_manager = IconManager()

        # App instance
        self.instance = self.check_instance()
        
        if self.instance is False:
            self.__init__backend()
            self.open_splash_screen()


        self.managing_window.mainloop()
    
    def __init__backend(self):
        """
        Function to construct the instance of the backend class and database file.
        There is one backend system for this application.
        """
        self._backend_sys_ = backend.ExpenseTrackerBackend(self.logget_out)
        database.create_database()


        
    def open_splash_screen(self):
        """
        Function to open splash screen of the application. 
        If there is a session file existing the user will access the main app.
        If not the log in system will pop up.
        """
        splash.splash_screen_window(self.splash_finished,self.managing_window,self.icon_manager)
    
    def splash_finished(self):
        """
        Function to decide wich part of the app should be opened next.
        -Login system ...
        -Expense Tracker Application...

        """
        session = self._backend_sys_.restore_user_session()
    
        if not session:
           self.login_interface = login_ui.ExpenseTrackerLogin(self.managing_window,self.login_finished,self._backend_sys_,self.icon_manager)
        
        
        if session:
            time.sleep(2)
            self.main_app_interface = main_app.get_startup_data(self.managing_window,self._backend_sys_,self.icon_manager,session)
    
        
    def login_finished(self,
                       id=int|None):
        """
        Function to open main app after user has already created an account.
        """
        main_app.get_startup_data(self.managing_window,self._backend_sys_,self.icon_manager,id)

    @safe_execute
    def logget_out(self):
        """
        Function to open login interface after user has already logget out 
        of their account.This is a test model
        """
        
        main_app.window.destroy()
        self.icon_manager.clear_all()
        
        if self.login_interface:
            #-Login interface = references the obj
            #-interface window = references ctk obj of the window 
            #-.deiconify() = makes the window appear in the screen
            time.sleep(2)
            self.login_interface.interface_window.deiconify()
        else:
            time.sleep(2)
            self.login_interface = login_ui.ExpenseTrackerLogin(self.managing_window,self.login_finished,self._backend_sys_,self.icon_manager)
        

    def check_instance(self) -> bool:
        """
        Function to check if there is another instance of this application
        currently running.
        """
        if kernel32.GetLastError() == ERROR_ALREADY_EXISTS:

            messagebox.showinfo("Expense Tracker","This application is already running.")

            kernel32.CloseHandle(mutex)

            raise SystemExit
        
        return False

       
Window_Manager()