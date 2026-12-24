    #-Module to manage all .png images and icons for Expense Tracker App.
    #-Developed by:Arben Bajrami 

from customtkinter import CTkImage
from PIL import Image 
from Utilities.ETA_helpers import resource_path



class IconManager:
    """
    Manager class for all the icons and images used inisde the application
    To use it first call the image initialiser for the cwi or current working interface.
    After that call the get image methond with the parameters Interface and image key.
    """
    def __init__(self) -> None:
        

        #-Container lists used to format each window dictionary 
        #-that is responsibile for that interfaces icons and images
        self.__expense_tracker_images__ = [ ]
        self.__authentification_images__ = [ ]
        self.__splash_images__ = [ ]
        self.__notifications_images__ = [ ]

        #-Serves as master Dict for all images in this manager
        self.interfaces = {
            "Splash":self.__splash_images__,
            "Authentification":self.__authentification_images__,
            "Main App":self.__expense_tracker_images__,
            "Notifications":self.__notifications_images__
        }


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


        # Used in New expense heading
        self.new_expense_icons_dict = {
            "Normal_exit_icon":CTkImage(light_image=Image.open(resource_path("assets\\New_expense\\Normal_exit_icon.png"))),
            "On_hover_exit_icon":CTkImage(light_image=Image.open(resource_path("assets\\New_expense\\On_hover_exit_icon.png")))     
        }

        # Used in expense history and approvals 
        self.expenses_approvals_icons_dict = {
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
        self.profile_icons_dict = {
            "Normal_exit_icon":CTkImage(light_image=Image.open(resource_path("assets\\New_expense\\Normal_exit_icon.png"))),
            "On_hover_exit_icon":CTkImage(light_image=Image.open(resource_path("assets\\New_expense\\On_hover_exit_icon.png"))),
            "Default_profile_pic":CTkImage(light_image=Image.open(resource_path("assets\\Sidebar\\Default_profile_icon.png")))
        }
        self.__expense_tracker_images__.append(
            (self.sidebar_icons_dict,
             self.pending_tasks_icons_dict,
             self.expenses_approvals_icons_dict,
             self.profile_icons_dict)
            )
    
    def authentification_images(self):
        """
        Function to initialise the images of Expense Tracker authentification Interface
        """
        self.login_system_images = {
            "Expense Tracker icon":CTkImage(light_image=Image.open(resource_path("assets\\Splash_and_Login\\Expense_icon.png"))),
            "Decoration":CTkImage(light_image=Image.open(resource_path("assets\\Splash_and_Login\\decoration.png"))),
            "Decoration text":CTkImage(light_image=Image.open(resource_path("assets\\Splash_and_Login\\decoration_text.png")))
        }

        self.__authentification_images__.append(self.login_system_images)
    
    def splash_images(self):
        """
        Function to initialise the images of Expense Tracker splash Interface
        """
        self.splash_img = {
            "Expense Tracker icon":CTkImage(light_image=Image.open(resource_path("assets\\Splash_and_Login\\Expense_icon.png"))),

        }
        self.__splash_images__.append(self.splash_img)

    def notifications_images(self):
        """
        Function to initialise the images of Expense Tracker notification system
        """
        self.notification_icons = {
            "Main icon":resource_path("assets\\Splash_and_Login\\Expense_icon.png")
        }
        self.__notifications_images__.append(self.notification_icons)
    
    def get_image(self,Interface:str,image_key:str) -> CTkImage|None|str:
        """
        Function to return the image based on Interface and image key.
        All images are stored inside dictionaries. to access them write the dict key
        belonging to the specified image

        Interface = current working page user has navigated to.
        image key = dictionary key to access the image.
        """

        #-Checks if provided interface exists in master dict
        if Interface in self.interfaces:

            #-Accesses the list of the interface provided
            for index in self.interfaces[Interface]:

                #-Checks wether it is tuple or dict
                #-If tuple iterates again to find the right dict for the icon
                if isinstance(index,tuple):
                    for tuple_index in index:
                        if image_key in tuple_index:
                            return tuple_index[image_key]


                #-Accesses the dict containing the image
                elif image_key in index:
                    return index[image_key]

        return None


    def clear_all(self):
        """
        Function to format all container lists.

        At the moment is still in test mode...
        """
        for index in self.__expense_tracker_images__:
            for dict in index:
                dict.clear()
        
        