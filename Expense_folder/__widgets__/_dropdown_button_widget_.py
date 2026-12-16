    #-Module to create a button wich opens a dropdown menu.
    #-Developed by:Arben Bajrami

import customtkinter as ctk
import tkinter as tk
from Utilities.responsive import Responsive
from __widgets__._tooltip_ import CTkToolTip

# Reminder:
# This widget was developed specifically as a filler component
# for the Expense Tracker application. It is not intended for
# general-purpose use or other systems without modification.
#
# If you are reviewing this code and do not understand its
# implementation, consult the original developer before modifying it.
#
# Note: Evaluate this code within the context of its intended purpose
# and the developer's experience at the time it was written.



ctk.deactivate_automatic_dpi_awareness = True

class DropdownButton(ctk.CTkButton,tk.Menu):
    """
    class to create and mange Dropdown button widget.
    """
    def __init__(self,master,button_x,button_y,side,image,scaler,callback,**kwargs) -> None:
        
        #-Class parameters. 
        self.master = master

        #-Choices the user can select to filter data
        self.choices = ["Time","Date","Approved","Declined","Hidden","Pending"]
        self.current_choice = None

        #-Padx and Pady coordinates for the button 
        self.button_x = button_x
        self.button_y = button_y 
        self.side = side

        self.image = image 
        self.scaler = scaler

        #-Instances
        self.button = None
        self.menu = None

        #-callback 
        self.callback = callback

       

    def initialize_button(self):
        """
        function to create the button.
        """
        self.button = ctk.CTkButton(
            self.master, 
            text="",
            image=self.image,
            fg_color='transparent',
            width=self.scaler.scale_w(40),
            height=self.scaler.scale_h(40),
            corner_radius=10,
            command=lambda: self.open_menu(),
            compound='left',
            font=("garamond",self.scaler.scale_font(25)),
            hover_color="#6495ED",
            )
        self.button.pack(side=self.side, padx=self.button_x, pady=self.button_y)

    
    def open_menu(self):
        """
        function to create the menu for this widget. 
        """
        x = self.button.winfo_rootx()
        y = self.button.winfo_rooty() + self.button.winfo_height()

        self.menu = tk.Menu(self.button, tearoff=False)

        for index,choice in enumerate(self.choices):
            self.menu.add_command(label=choice,command=lambda value=choice: self._selected_choice(value))

            if index == 1:  
                self.menu.add_separator()
        
        self.menu.post(x, y)

    def _selected_choice(self,choice):
        """
        Update the text of the button with the new selected choice. 
        """
        self.current_choice = choice
        self.button.configure(text=choice)
        self.callback()


    def get_choice(self):
        """
        returns the selected choice by the user
        """
        return self.current_choice




if __name__ == "__main__":

    root = ctk.CTk()
    root.title("Menubutton Test")
    root.geometry("350x220")
    root.configure(bg="#F0EAD6")

    root_scaler = Responsive(root)

    dropdown = DropdownButton(root,20,20,side='left',image=None,scaler=root_scaler)
    dropdown.initialize_button()
    tooltip = CTkToolTip(dropdown.button,message=f"Filter by: ",text_size=20)


    def check_choice():
        tooltip_msg = dropdown.get_choice()
        tooltip.configure_text(new_text=f"Filter by:{tooltip_msg}")
        root.after(300, check_choice)

    check_choice()
    root.mainloop()
