    #-Overlay Dialog window with a semi-transparent background 
    #-Developed by:Arben Bajrami

import tkinter as tk
import customtkinter as ctk
from Utilities.ETA_helpers import get_physical_resolution ,resource_path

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

class OverlayDialog():
    """
    Overlayed Dialog window for Expense Tracker.
    """

    def __init__(self, root, width=None, height=None, alpha=0.8, overlay_color="#000000"):

        self.root = root
        self.width = width
        self.height = height
        self.alpha = alpha
        self.overlay_color = overlay_color
        self.visible = False

        #-Initialises with creating the overlay window.
        self._build_overlay()
        self._bind_focus_events()

       
    def _build_overlay(self):
        """
        This function creates a fullscreen layer window so the user does not have access to the main 
        app beacuse it is supposed to do the required action on the dialog window.
        """

        self.overlay = tk.Toplevel(self.root)
        self.overlay.withdraw()
        self.overlay.overrideredirect(True)
        self.overlay.attributes('-alpha', self.alpha)
        self.overlay.configure(bg=self.overlay_color)
        screen_w,screen_h = get_physical_resolution()
        self.overlay.geometry(f"{screen_w}x{screen_h}+0+0")
        self.overlay.update_idletasks()
        
        self._build_dialog()    

    def _build_dialog(self):
        """
        This function creates the dialog window wich allows user to do certain actions 
        and cannot focus out of the dialog but there is an exit button on the app(ETA)
        """
        self.dialog = tk.Toplevel(self.root)
        self.dialog.withdraw()
        self.dialog.overrideredirect(True)
        self.dialog.attributes('-transparentcolor',self.overlay_color)
        self.dialog.configure(bg=self.overlay_color)
        screen_w,screen_h = get_physical_resolution()
       
        x = (screen_w - self.width) // 2
        y = (screen_h - self.height) // 2
        self.dialog.geometry(f"{self.width}x{self.height}+{x}+{y}")
        self.dialog.update_idletasks()

        #-Internal container for this widget.
        self.container = ctk.CTkFrame(self.dialog, fg_color="#6F8FAF",corner_radius=15,border_color='white',border_width=2)
        self.container.pack(expand=True, fill="both",padx=2,pady=2)


    # --- EVENTS ---
    def _bind_focus_events(self):
        """
        This function binds a focus event.
            focus in --> Checks if overlay + dialog are visible --> lifts the windows.
            focus out --> Checks if there is no focus --> and completly withdraws both of the windows.
        """
        for win in (self.root, self.overlay, self.dialog):
            win.bind("<FocusIn>", self._on_focus_in)
            win.bind("<FocusOut>", self._on_focus_out)

    def _on_focus_in(self, event=None):
        if self.visible:
            self.keep_on_top()

    def _on_focus_out(self, event=None):
        if not self._focus_within_app():
            self.hide()

    def _focus_within_app(self):
        """Return True if focus is within root, overlay, or dialog."""
        for win in (self.root, self.overlay, self.dialog):
            try:
                focused_widget = win.focus_displayof()
                if focused_widget and focused_widget.winfo_toplevel() == win:
                    return True
            except tk.TclError:
                pass
        return True


    # --- VISIBILITY ---
    def show(self):
        """
        Shows the overlay + dialog window wigets.
        """
        if self.visible:
            return
        self.visible = True
        self.overlay.deiconify()
        self.dialog.deiconify()
        self.keep_on_top()

    def hide(self):
        """
        Hides the overlay + dialog window widgets.
        """
        if not self.visible:
            return
        self.overlay.withdraw()
        self.dialog.withdraw()
        self.visible = False

    # --- STACK MAINTENANCE ---
    def keep_on_top(self):
        """
        Keep overlay and dialog always above root.
        """
        try:
            self.overlay.lift(self.root)
            self.dialog.lift(self.overlay)
            self.overlay.update_idletasks()
            self.dialog.update_idletasks()
        except tk.TclError:
            pass

   