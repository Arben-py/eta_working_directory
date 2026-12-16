    #-Module to handle application responsivnes
    #-Developed by:Arben Bajrami

"""
At the moment this module is still underdevelopment for precise scaling on hight dpi cases..

Recommended resolution: if possible 1920x1080 or 1680x1050
Recommended DPI scale = 100% or 125%
"""

import customtkinter as ctk
from customtkinter.windows.widgets.scaling.scaling_tracker import ScalingTracker
ctk.deactivate_automatic_dpi_awareness = True



class Responsive:
    """Responsive layout and reverse scaling manager."""

    def __init__(self, window, base_width=1920, base_height=1080):
        self.window = window
        
        self.dpi_scale = ScalingTracker.get_window_scaling(window)
        self.base_width = base_width
        self.base_height = base_height
       
        self.new_dpi = None
        #self._watch_dpi_change()
        self.calculate_scaling_factor()

    def _watch_dpi_change(self):
            """Continuously checks for DPI changes."""

            self.window.update_idletasks()
            new_dpi = ScalingTracker.get_window_scaling(self.window)
            if new_dpi != self.dpi_scale:
                self.on_dpi_change(self.window, new_dpi)

            #self.window.after(300, self._watch_dpi_change)


    def on_dpi_change(self,window,window_new_dpi):
        """Triggered automatically when monitor DPI changes."""

        if abs(window_new_dpi - self.dpi_scale) < 0.10:
                return

        if window_new_dpi is not None:  
            self.new_dpi = window_new_dpi
        else:
            self.new_dpi = None
        
    def calculate_scaling_factor(self) -> int:
        """ Calculates the scaling factor based on the logic resolution of the device."""

        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()

        self.width_ratio = round(screen_width / self.base_width,3)
        self.height_ratio = round(screen_height / self.base_height,3)
        self.font_ratio = min(self.width_ratio,self.height_ratio)

    
    def scale_w(self, value: int) -> int:
        """ Function to scale the value given as a width."""

        base_dpi = 1.0
        old_dpi = self.dpi_scale
        new_dpi = self.new_dpi

        width_resolution_scaled = int(value*self.width_ratio)
        return width_resolution_scaled

        #if base_dpi < old_dpi:
        #    width = int(width_resolution_scaled / old_dpi)

        #    if old_dpi >= 1.50:
        #        correction_factor = 0.8 * old_dpi + 0.1
        #        width *= correction_factor
            
        #    return int(width)
        
        #elif base_dpi > old_dpi:
        #    return int(width_resolution_scaled * old_dpi)
        #else:
        #    return width_resolution_scaled


    def scale_h(self, value: int) -> int:
        """ Function to scale the value given as a height."""

        base_dpi = 1.0
        old_dpi = self.dpi_scale
        new_dpi = self.new_dpi

        height_resolution_scaled = int(value*self.height_ratio)
        #if old_dpi >= 1.50:
        #    height_ratio = 0.6
        #    height_resolution_scaled = int(value*height_ratio)
        #    return height_resolution_scaled

        return height_resolution_scaled

        #if base_dpi < old_dpi:
        #    height = int(height_resolution_scaled / old_dpi)

        #    if old_dpi >= 1.50:
        #        correction_factor = 0.8 * old_dpi + 0.1
        #        height *= correction_factor

        #   return int(height)
        
        #elif base_dpi > old_dpi:
        #    return int(height_resolution_scaled * old_dpi)
        #else:
        #   return height_resolution_scaled
            
    def scale_font(self, size: int) -> int:
        """Function to scale the value given as a font size."""

        old_dpi = self.dpi_scale
        new_dpi = self.new_dpi
        base_dpi = 1.0
        
        font_resolution_scaled = int(size*self.font_ratio)
        return font_resolution_scaled

        #if base_dpi < old_dpi:
        #    new_size = int(round(font_resolution_scaled / old_dpi))
        #    rounded_new_size = int(max(new_size,12))

        #    if old_dpi >= 1.50:
        #        correction_factor = 0.8 * old_dpi + 0.1
        #        rounded_new_size *= correction_factor

        #    return int(max(rounded_new_size,10))
        
        #elif base_dpi > old_dpi:
        #    new_size = int(round(font_resolution_scaled * old_dpi))
        #    return int(max(new_size,10))
        #else:
        #    return font_resolution_scaled
            
    def scale_padx(self, size:int) -> int:
        """Function to scale the value given as a padx size"""

        old_dpi = self.dpi_scale
        new_dpi = self.new_dpi
        base_dpi = 1.0

        padx_resolution_scaled = int(size*self.width_ratio)
        if old_dpi >= 1.50:
             pass
        return padx_resolution_scaled 

        #if base_dpi < old_dpi:
        #    padx = int(padx_resolution_scaled / old_dpi)

        #    if old_dpi >= 1.50:
        #        correction_factor = 0.8 * old_dpi + 0.1
        #        padx *= correction_factor
        #    return int(padx)


        #elif base_dpi > old_dpi:
        #    return int(padx_resolution_scaled * old_dpi)
        #else:
        #    return padx_resolution_scaled
            
    def scale_pady(self,size:int) -> int:
        """Function to scale the value given as a pady size"""

        old_dpi = self.dpi_scale
        new_dpi = self.new_dpi
        base_dpi = 1.0

        pady_resolution_scaled = int(size*self.height_ratio)
        if old_dpi >= 1.50:
            height_ratio = 0.30
            pady_resolution_scaled = int(size*height_ratio)
            return pady_resolution_scaled


        return int(pady_resolution_scaled)

        #if base_dpi < old_dpi:
        #    pady = int(pady_resolution_scaled / old_dpi)

        #    if old_dpi >= 1.50:
        #            correction_factor = 0.8 * old_dpi + 0.1
        #            pady *= correction_factor
        #    return int(pady)


        #elif base_dpi > old_dpi:
        #    return int(pady_resolution_scaled * old_dpi)
        #else:
        #    return pady_resolution_scaled       
        
    