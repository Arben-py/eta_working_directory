    #-Module to manage all .png images and icons for Expense Tracker App.
    #-Developed by:Arben Bajrami 

from customtkinter import CTkImage
from PIL import Image 
from Utilities.ETA_helpers import resource_path



class IconManager:
    """
    Manager class for all the icons and images used inisde the application
    """
    def __init__(self) -> None:
        

        #-Container lists used to format each window dictionary 
        #-that is responsibile for that interfaces icons and images
        self.__expense_tracker_images__ = [ ]
        self.__authentification_images__ = [ ]
        self.__splash_images__ = [ ]


    def expense_tracker_images(self):
        """
        Function to initialise the images of Expense Tracker main app Interface
        """
                
        # Used in sidebar. main application window.
        self.sidebar_icons_dict =  {
            "Default_profile_pic":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Default_profile_icon.png"))),

            "Normal_home_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Normal_homepage_icon.png"))),
            "On_hover_home_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\On_hover_homepage_icon.png"))),

            "Normal_expense_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Normal_expenses_icon.png"))),
            "On_hover_expense_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\On_hover_expenses_icon.png"))),

            "Normal_trips_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Normal_trips_icon.png"))),
            "On_hover_trips_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\On_hover_trips_icon.png"))),

            "Normal_approvals_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Normal_approval_icon.png"))),
            "On_hover_approvals_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\On_hover_approval_icon.png"))),

            "Normal_settings_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Normal_settings_icon.png"))),
            "On_hover_settings_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\On_hover_settings_icon.png"))),

            "Normal_support_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Normal_support_icon.png"))),
            "On_hover_support_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\On_hover_support_icon.png")))
        }

        # Used in Homepage pending tasks frame.
        self.pending_tasks_icons_dict = {
            "Pending": CTkImage(light_image=Image.open(resource_path("assets\\Homepage\\Pending_status_icon.png"))),
            "Unreported": CTkImage(light_image=Image.open(resource_path("assets\\Homepage\\Unreported_expense_icon.png"))),
            "Declined": CTkImage(light_image=Image.open(resource_path("assets\\Homepage\\Declined_expense_icon.png"))),
            "Hidden": CTkImage(light_image=Image.open(resource_path("assets\\Homepage\\Hidden_status_icon.png")))
        }

        self.__expense_tracker_images__.append(self.sidebar_icons_dict)
        self.__expense_tracker_images__.append(self.pending_tasks_icons_dict)

        # Used in New expense heading
        new_expense_icons_dict = {
            "Normal_exit_icon":CTkImage(light_image=Image.open(resource_path("assets\\New_expense\\Normal_exit_icon.png"))),
            "On_hover_exit_icon":CTkImage(light_image=Image.open(resource_path("assets\\New_expense\\On_hover_exit_icon.png")))     
        }

        # Used in expense history and approvals 
        expenses_approvals_icons_dict = {
            "Normal_view_details_icon":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\Normal_expense_details_icon.png"))),
            "On_hover_view_details_icon":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\On_hover_expense_details_icon.png"))),

            "Normal_leave_icon":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\Normal_leave_icon.png"))),
            "On_hover_leave_icon":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\On_hover_leave_icon.png"))),

            "Normal_filter_icon":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\Normal_filter_icon.png"))),
            "On_hover_filter_icon":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\On_hover_filter_icon.png"))),

            "Approved_expense":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\Approved_expense_icon.png"))),
            "Declined_expense":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\Declined_expenses_icon.png"))),
            "Hidden_expense":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\Hidden_expenses_icon.png"))),
            "Pending_expense":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\Pending_expenses_icon.png"))),
        }

        # Used in Profile
        profile_icons_dict = {
            "Normal_exit_icon":CTkImage(light_image=Image.open(resource_path("assets\\New_expense\\Normal_exit_icon.png"))),
            "On_hover_exit_icon":CTkImage(light_image=Image.open(resource_path("assets\\New_expense\\On_hover_exit_icon.png"))),
            "Default_profile_pic":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Default_profile_icon.png")))
        }
    
    def authentification_images(self):
        """
        Function to initialise the images of Expense Tracker authentification Interface
        """
    
    def splash_images(self):
        """
        Function to initialise the images of Expense Tracker splash Interface
        """
    
    def clear_expense_tracker_images(self):
        """
        Function to format the main app icons for test purpuses.
        """
        for dict in self.__expense_tracker_images__:
            dict.clear()



# Used in sidebar. main application window.
sidebar_icons_dict =  {
    "Default_profile_pic":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Default_profile_icon.png"))),

    "Normal_home_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Normal_homepage_icon.png"))),
    "On_hover_home_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\On_hover_homepage_icon.png"))),

    "Normal_expense_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Normal_expenses_icon.png"))),
    "On_hover_expense_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\On_hover_expenses_icon.png"))),

    "Normal_trips_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Normal_trips_icon.png"))),
    "On_hover_trips_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\On_hover_trips_icon.png"))),

    "Normal_approvals_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Normal_approval_icon.png"))),
    "On_hover_approvals_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\On_hover_approval_icon.png"))),

    "Normal_settings_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Normal_settings_icon.png"))),
    "On_hover_settings_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\On_hover_settings_icon.png"))),

    "Normal_support_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Normal_support_icon.png"))),
    "On_hover_support_icon":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\On_hover_support_icon.png")))
}

# Used in Homepage pending tasks frame.
pending_tasks_icons_dict = {
    "Pending": CTkImage(light_image=Image.open(resource_path("assets\\Homepage\\Pending_status_icon.png"))),
    "Unreported": CTkImage(light_image=Image.open(resource_path("assets\\Homepage\\Unreported_expense_icon.png"))),
    "Declined": CTkImage(light_image=Image.open(resource_path("assets\\Homepage\\Declined_expense_icon.png"))),
    "Hidden": CTkImage(light_image=Image.open(resource_path("assets\\Homepage\\Hidden_status_icon.png")))
}

# Used in New expense heading
new_expense_icons_dict = {
    "Normal_exit_icon":CTkImage(light_image=Image.open(resource_path("assets\\New_expense\\Normal_exit_icon.png"))),
    "On_hover_exit_icon":CTkImage(light_image=Image.open(resource_path("assets\\New_expense\\On_hover_exit_icon.png")))     
}

# Used in expense history and approvals 
expenses_approvals_icons_dict = {
    "Normal_view_details_icon":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\Normal_expense_details_icon.png"))),
    "On_hover_view_details_icon":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\On_hover_expense_details_icon.png"))),

    "Normal_leave_icon":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\Normal_leave_icon.png"))),
    "On_hover_leave_icon":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\On_hover_leave_icon.png"))),

    "Normal_filter_icon":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\Normal_filter_icon.png"))),
    "On_hover_filter_icon":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\On_hover_filter_icon.png"))),

    "Approved_expense":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\Approved_expense_icon.png"))),
    "Declined_expense":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\Declined_expenses_icon.png"))),
    "Hidden_expense":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\Hidden_expenses_icon.png"))),
    "Pending_expense":CTkImage(light_image=Image.open(resource_path("assets\\Expenses_and_Approvals\\Pending_expenses_icon.png"))),
}

# Used in Profile
profile_icons_dict = {
    "Normal_exit_icon":CTkImage(light_image=Image.open(resource_path("assets\\New_expense\\Normal_exit_icon.png"))),
    "On_hover_exit_icon":CTkImage(light_image=Image.open(resource_path("assets\\New_expense\\On_hover_exit_icon.png"))),
    "Default_profile_pic":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Default_profile_icon.png")))
}

# Used in splash and log in
splash_login_icons_dict = {
    "Expense Tracker icon":CTkImage(light_image=Image.open(resource_path("assets\\Splash_and_Login\\Expense_icon.png"))),
    "Decoration":CTkImage(light_image=Image.open(resource_path("assets\\Splash_and_Login\\decoration.png"))),
    "Decoration text":CTkImage(light_image=Image.open(resource_path("assets\\Splash_and_Login\\decoration_text.png")))
}


# Used in winotify Notifications 
notifications = {
    "Main icon":resource_path("assets\\Splash_and_Login\\Expense_icon.png")

}