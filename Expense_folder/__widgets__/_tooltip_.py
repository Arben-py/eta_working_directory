    #-Tooltip widget for normal widgets and charts
    #-Developed by:Arben Bajrami

import customtkinter as ctk
from tkinter import Toplevel
import time
from customtkinter.windows.widgets.scaling.scaling_tracker import ScalingTracker
from Utilities.ETA_helpers import safe_execute

ctk.deactivate_automatic_dpi_awareness = True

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



class CTkToolTip(Toplevel):
    """
    Windows tooltip with corner radius, transparent background, and delay.
    """

    def __init__(self, 
                widget,
                message, 
                text_size,
                corner_radius=10, 
                bg_color="#A7C7E7",
                follow = True,
                border_width=1, 
                border_color="white",
                alpha=0.95, 
                padding=(10,2), 
                x_offset = +20,
                y_offset = +10,
                delay=0.1, 
                **messagekwargs
                ):
        
        super().__init__()
        
        # TopLevel window attributes
        self.widget = widget
        self.withdraw()
        self.overrideredirect(True)
        self.attributes("-topmost",True)
        self.resizable(width=False, height=False)
        self.attributes('-alpha', alpha)

        # Transparent background outside frame
        self.transparent_color = "#000001"
        self.configure(bg=self.transparent_color)
        self.attributes('-transparentcolor', self.transparent_color)

        # Frame and label attributes
        self.bg_color = bg_color
        self.corner_radius = corner_radius
        self.border_width = border_width
        self.border_color = border_color
        self.padding = padding
        self.disable = False
        self.delay = delay
        self.after_id = None 
        self.follow = follow
        self.x_offset = x_offset
        self.y_offset = y_offset

        # message variable and attribute
        self.messageVar = ctk.StringVar()
        self.message = message 
        self.messageVar.set(self.message)
        self.text_size = text_size

        #Visibility status attributes
        self.status = "outside"
        self.last_moved = 0
        self.attributes('-alpha', alpha)


        # Frame with corner radius
        self.frame = ctk.CTkFrame(
            self, fg_color="#A7C7E7", corner_radius=self.corner_radius,
            border_width=1, border_color="white"
        )
        self.frame.pack(fill="both", expand=True, padx=1, pady=1)

        self.label = ctk.CTkLabel(self.frame, 
                                  textvariable=self.messageVar,
                                    **messagekwargs,
                                    font=("Tahoma",text_size)
                                    )
        self.label.pack(fill="both", padx=self.padding[0]+self.border_width,
                        pady=self.padding[1]+self.border_width, expand=True)
        
        self.widget.bind("<Enter>", self.on_enter, add="+")
        self.widget.bind("<Leave>", self.on_leave, add="+")
        self.widget.bind("<Motion>", self.on_enter, add="+")
        self.widget.bind("<B1-Motion>", self.on_enter, add="+")
        self.widget.bind("<Destroy>", lambda _: self.hide(), add="+")

    @safe_execute
    def show(self) -> None:
        """
        Enable the widget.
        """
        self.disable = False

    @safe_execute
    def on_enter(self, event) -> None:
        """
        Processes motion within the widget including entering and moving.
        """

        if self.disable:
            return
        self.last_moved = time.time()

        # Set the status as inside for the very first time
        if self.status == "outside":
            self.status = "inside"

        # If the follow flag is not set, motion within the widget will make the ToolTip dissapear
        if not self.follow:
            self.status = "inside"
            self.withdraw()

        # Calculate available space on the right side of the widget relative to the screen
        root_width = self.winfo_screenwidth()
        widget_x = event.x_root
        space_on_right = root_width - widget_x

        # Calculate the width of the tooltip's text based on the length of the message string
        text_width = self.label.winfo_reqwidth()

        # Calculate the offset based on available space and text width to avoid going off-screen on the right side
        offset_x = self.x_offset
        if space_on_right < text_width + 20:  # Adjust the threshold as needed
            offset_x = -text_width - 20  # Negative offset when space is limited on the right side

        # Offsets the ToolTip using the coordinates od an event as an origin
        self.geometry(f"+{event.x_root + offset_x}+{event.y_root + self.y_offset}")

        # Time is in integer: milliseconds
        self.after(int(self.delay * 1000), self._show)

    @safe_execute
    def on_leave(self, event=None) -> None:
        """
        Hides the ToolTip temporarily.
        """

        if self.disable: return
        self.status = "outside"
        self.withdraw()
    
    @safe_execute
    def _show(self) -> None:
        """
        Displays the ToolTip.
        """
        if not self.widget.winfo_exists():
            self.hide()
            self.destroy()

        if self.status == "inside" and time.time() - self.last_moved >= self.delay:
            self.status = "visible"
            self.deiconify()

    @safe_execute
    def hide(self) -> None:
        """
        Disable the widget from appearing.
        """
        if not self.winfo_exists():
            return
        self.withdraw()
        self.disable = True
        
    @safe_execute
    def configure_text(self,new_text):
        self.messageVar.set(new_text)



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


class CTkToolTip_Chart_Version(Toplevel):
    """
    Windows tooltip with corner radius, transparent background, and delay.(Chart Version)
    """
    _instances = {}
    def __init__(self, widget, corner_radius=10, bg_color="#A7C7E7", border_width=1, border_color="white",text_size=None,
                 alpha=0.95, padding=(10,2), delay=0.2, **kwargs):
        CTkToolTip_Chart_Version._instances[widget] = self
        super().__init__()
        self.widget = widget
        self.withdraw()
        self.overrideredirect(True)
        self.resizable(width=False, height=False)
        self.attributes('-alpha', alpha)

        # Transparent background outside frame
        self.transparent_color = "#000001"
        self.configure(bg=self.transparent_color)
        self.attributes('-transparentcolor', self.transparent_color)

        self.bg_color = bg_color
        self.corner_radius = corner_radius
        self.border_width = border_width
        self.border_color = border_color
        self.padding = padding
        self.delay = delay
        self.after_id = None 
        self.active = False

        self.messageVar = ctk.StringVar()
        self.text_size = text_size

        # Frame with corner radius
        self.frame = ctk.CTkFrame(
            self, fg_color=self.bg_color, corner_radius=self.corner_radius,
            border_width=self.border_width, border_color=self.border_color
        )
        self.frame.pack(fill="both", expand=True, padx=1, pady=1)

        self.label = ctk.CTkLabel(self.frame, textvariable=self.messageVar,font=("Tahoma",self.text_size), fg_color=bg_color,**kwargs)
        self.label.pack(fill="both", padx=self.padding[0]+self.border_width,
                        pady=self.padding[1]+self.border_width, expand=True)
    @classmethod
    def get_instance(cls, widget):
        return cls._instances.get(widget)

    def show(self, text=None, x=None, y=None):
        """Update text and position, then show tooltip after delay"""

      
        self.active = True

        if text is not None:
            self.messageVar.set(text)
            
        self.geometry(f"+{x+10}+{y+10}")

        if self.after_id:
            self.after_cancel(self.after_id)
            self.after_id = None 
        self.after_id = self.after(int(self.delay*1000), self.visible)
    
    def visible(self):
        if not self.widget.winfo_exists():
            self.hide()
            self.destroy()

        if not self.widget.winfo_ismapped():
            self.hide()
            return


        if self.active is True:
            self.deiconify()

    def hide(self):
        if not self.winfo_exists():
            return
        if self.after_id:
            self.after_cancel(self.after_id)
            self.after_id = None
        self.withdraw()
        self.active = False