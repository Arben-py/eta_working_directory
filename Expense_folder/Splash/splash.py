# -*- coding: utf-8 -*-

import tkinter as tk 
import math 
import customtkinter as ctk
import time
import threading
from tkinter import TclError
from Utilities.ETA_helpers import LoadingSimulator
from Utilities.icons import IconManager
from Utilities.constants import VERSION


      
def smooth_fill(progressbar,progress_bar_percentage,splash_finished,splash_window,loading_dots):
      """Smoothly fills the CTkProgressBar in 'duration' seconds using ease-in-out."""

      duration = 7
      steps = 260 # more steps = smoother animation
      delay = duration / steps

      for i in range(steps + 1):
            t = i / steps  # normalized time (0.0–1.0)
            # Ease-in-out function using cosine
            smooth_t = 0.5 * (1 - math.cos(math.pi * t))
            if smooth_t < 1.0:
                  progressbar.set(smooth_t)
                  progress_bar_percentage.configure(text=f"{int(smooth_t * 100)}%")
                  time.sleep(delay)
            else:
                  check_progress_bar(smooth_t,splash_finished,splash_window,loading_dots)


def splash_screen_window(splash_finished,master,icon_manager):

      splash_window = tk.Toplevel(master)
      width_of_window = 600
      height_of_window = 400

      screen_width = splash_window.winfo_screenwidth()
      screen_height = splash_window.winfo_screenheight()
      x_coordinate = (screen_width/2)-(width_of_window/2)
      y_coordinate = (screen_height/2)-(height_of_window/2)
      splash_window.geometry("%dx%d+%d+%d" %(width_of_window,height_of_window,x_coordinate,y_coordinate))

      splash_window.configure(bg="gray")
      splash_window.attributes("-transparentcolor","gray")
      splash_window.attributes("-topmost",True)
      splash_window.overrideredirect(True) 

      icon_manager.splash_images()

      
      frame = ctk.CTkFrame(
            master=splash_window,
            fg_color="#11a2f6",
            corner_radius=15
      )
      frame.pack(fill='both',expand=True)

      center_label = ctk.CTkLabel(
            frame,
            text="Track smarter. Spend wiser.",
            font=("fjord",30),
            text_color="#ffffff"
      )
      center_label.pack(anchor="n",pady=(60,50))

      loading_label = ctk.CTkLabel(
            frame,
            text="Loading...",
            font=("fjord",22),
            text_color="#ffffff"
      )
      loading_label.pack(anchor="center")

      version_label = ctk.CTkLabel(
            frame,
            text= f"    Expense Tracker    v{VERSION}",
            font=("Garamond",16,'bold'),
            text_color='#ffffff',
            image=icon_manager.get_image("Splash","Expense Tracker icon"),
            compound="left"
      )
      version_label.pack(side="bottom",padx=20,pady=10)

      progress_bar = ctk.CTkProgressBar(
            frame,
            corner_radius=15,
            height=30,
            width=380,
            progress_color="#ffffff",
            fg_color="#11a2f6",
            mode="determinate",
            determinate_speed=3,
      )
      progress_bar.pack(anchor="center",pady=(15,10))
      progress_bar.set(0)

      progress_bar_percentage = ctk.CTkLabel(
            frame,
            text="0%",
            font=("Garamond", 20),
            text_color="#ffffff",
      )
      progress_bar_percentage.pack(anchor="center")

      loading_dots = LoadingSimulator(False,loading_label,800)
      loading_dots.enable_loading()     
      thread =  threading.Thread(target=smooth_fill, args=(progress_bar,progress_bar_percentage,splash_finished,splash_window,loading_dots)).start()

    
def check_progress_bar(smooth_t,_splash_,splash_window,loading_dots): 
      if smooth_t == 1.0:
            loading_dots.stop()
            try:
                  splash_window.destroy()
                  _splash_()
            except TclError as error:
                  print("Error found while trying to destroy splash toplevel window", error)
                  splash_window.destroy()
                  _splash_()



if __name__ == "__main__":
    splash_screen_window()