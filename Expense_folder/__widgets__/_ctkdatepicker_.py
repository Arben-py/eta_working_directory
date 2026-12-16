    #-Date picker widget using customtkinter 
    #-Developed by:Arben Bajrami.

import customtkinter as ctk
from tkcalendar import Calendar
import datetime
import tkinter as tk
import ctypes
from Utilities.constants import GWL_STYLE,WS_CAPTION,WS_SYSMENU,SWP_FRAMECHANGED,SWP_NOMOVE,SWP_NOSIZE,SWP_NOZORDER
from tkinter import ttk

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

class CtkDatePicker(ctk.CTkComboBox):
    """
    Date picker widget wth dropdown calendar widget.
    Designet to look like a combobox for better ui design. 
    This widget is designet and build to satisfuy the needs of the Expense Tracker Application,
    and some of the code will have one specific design hardcoded.
    """
    def __init__(self,master,scaler=None,**kwargs):
        super().__init__(master,**kwargs)

        #-Defines if the dropdown is existing or Not. Will change later on the code...
        self._dropdown_window_ = None 
        self.scaler = scaler
        
        #-Set the entry of combobox the todays date.
        today = datetime.date.today().strftime("%Y-%m-%d")
        self.set(today)

        #-Binds the event wich calls a delayer function.
        self.bind("<Button-1>",lambda e:self._clicked)


    def _clicked(self, event=None):
        """
        Delayer Function to call the dropdown function after a certain time.
        """
        self.after(180, self._open_calendar)

    def _open_calendar(self):
        """
        Function wich opens the dropdown window and display calendar widget.
        """
        if self._dropdown_window_ and self._dropdown_window_.winfo_exists():
            self._close_calendar()
            return
        width = 300
        height = 180

        x = self.winfo_rootx()
        y = self.winfo_rooty() + self.winfo_height() + 2

        #-Window Attributes & Parameters...
        self._dropdown_window_ = tk.Toplevel(self)
        self._dropdown_window_.geometry(f"{width}x{height}+{x}+{y}")
        self._dropdown_window_.update_idletasks()
        self._dropdown_window_.minsize(300, 180)
        self._dropdown_window_.maxsize(300, 180)
        self._dropdown_window_.wm_attributes("-topmost", True)
        self._dropdown_window_.after(10,lambda:self._strip_title_keep_shadow())

        #-Child internal widgets...
        frame = ctk.CTkFrame(
            self._dropdown_window_,
            fg_color="lightblue",
            border_color='white',
            border_width=2,
            height=300,
            corner_radius=0
        )   
        frame.pack(fill="both")
        frame.pack_propagate(False)

        cal = Calendar(
            master=frame,
            selectmode="day",
            year=datetime.date.today().year,
            month=datetime.date.today().month,
            day=datetime.date.today().day,
            background="#6F8FAF",
            foreground="white",
            selectbackground="#4A90E2",
            selectforeground="white",
            disabledbackground="#A9C6E8",
            bordercolor="#4A90E2",
            normalforeground="black",
            weekendforeground="blue",
            headersbackground="#4A90E2",
            headersforeground="black",
            
        )
        cal.pack(padx=5,pady=(5,0),fill='both',)
        cal.bind("<<CalendarSelected>>",lambda e: self.select_date(e,cal))
        self._dropdown_window_.bind("<FocusOut>", lambda e: self.focus_check(cal,frame))

        print("Theme:", ttk.Style().theme_use())
        print("Calendar size:", cal.winfo_reqwidth(), cal.winfo_reqheight())

    def focus_check(self,calendar,frame):
        """
        Function to check where the focus is and decide the next action... 
        """
        #-Define widget paths.
        calendar_path = str(calendar)
        base_path_for_cal_button_2 = str(calendar_path + ".!frame.!frame.!button2")
        base_path_for_cal_button = str(calendar_path + ".!frame.!frame.!button")
        base_path_for_cal_button_3 = str(calendar_path + ".!frame.!frame2.!button")
        base_path_for_cal_button_4 = str(calendar_path + ".!frame.!frame2.!button2")
        ctk_frame = str(frame)
        toplevel = str(self._dropdown_window_)

        alloed_widget_paths = [
            calendar_path,
            base_path_for_cal_button,
            base_path_for_cal_button_2,
            base_path_for_cal_button_3,
            base_path_for_cal_button_4,
            ctk_frame,
            toplevel
        ]

        focused_widget = str(self.focus_get())

        if focused_widget not in alloed_widget_paths:
            self._close_calendar()

    def select_date(self,event,cal):
        """
        Function to update the widget after selection
        """
        date_obj = cal.selection_get()
        self.set(date_obj.strftime("%Y-%m-%d"))
        self._dropdown_window_.after(500,lambda:self._close_calendar())
      

    def _close_calendar(self):
        """
        Function to close the widget and update the state variable.
        """
        if self._dropdown_window_ and self._dropdown_window_.winfo_exists():
            self._dropdown_window_.destroy()

        self._dropdown_window_ = None


    def _strip_title_keep_shadow(self):
        """
        Internal function wich modifies the dropdown window to remove its title bar ,
        but keep the thick frame around it so this window can have a shadow around it.
        """

        hwnd = ctypes.windll.user32.GetParent(self._dropdown_window_.winfo_id())
        style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_STYLE)
        
        # We ONLY remove the Caption and System Menu.
        # We leave the "Thick Frame" bit alone so the shadow stays.
        new_style = style & ~WS_CAPTION & ~WS_SYSMENU
        
        ctypes.windll.user32.SetWindowLongW(hwnd, GWL_STYLE, new_style)
        ctypes.windll.user32.SetWindowPos(
            hwnd, 0, 0, 0, 0, 0, 
            SWP_NOMOVE | SWP_NOSIZE | SWP_NOZORDER | SWP_FRAMECHANGED
        )

        #-Locks the dropdown geometry size since the os has no controll over this widget.
        self._dropdown_window_.minsize(300, 180)
        self._dropdown_window_.maxsize(300, 180)
        self._dropdown_window_.update()


if __name__ == "__main__":
    root = ctk.CTk()
    root.geometry("400x300")
    root.configure(bg="red")
    style = ttk.Style()
    style.theme_use("clam")
    datepicker = CtkDatePicker(root,
           font=("Garamond", 25),
            text_color='white',
            fg_color='#87CEFA', 
            corner_radius=8,
            state='readonly',
            width=560)
    datepicker.pack(expand=True)
    root.mainloop()