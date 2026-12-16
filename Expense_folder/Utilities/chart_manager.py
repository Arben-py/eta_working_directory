    #-Diagram chart manager module.
    #-Creates and manages the matplotlib chart objectc for Expense Tracker App
    #-Developed by:Arben Bajrami



import matplotlib.pyplot as plt
from Utilities.ETA_helpers import format_week_range
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from __widgets__._tooltip_ import CTkToolTip_Chart_Version
from matplotlib.ticker import FuncFormatter
import numpy as np
from Utilities.constants import CHART_FIRST_LOAD,CHART_RELOAD,DAY_TO_DAY_CHART_EMPTY,WEEKLY_CHART_EMPTY


class Chart_Manager:
    """
    Class manager for chart objects in Expense Tracker App.
    """
    def __init__(self,master,update_ui_func,scaler,backend) -> None:

        # Defining the class parameters...
        self.master = master
        self.update_ui_func = update_ui_func
        self.scaler = scaler
        self.tooltip = None
        self.counter_diagram_func = int(0)
        self.internal_chart_chache = {
            "day_to_day": None,
            "weekly_report": None
        }
        self.day_to_day_chart_categories = ['Mon.', 'Tue.', 'Wed.', 'Thur.', 'Fri.', 'Sat.', 'Sun.']
        self.chart_width = self.scaler.scale_w(7) 
        self.chart_height = 45
        self.bar_width = 0.05
        self.gap_ratio = 0.05
        self.day_to_day_chart = None
        self.weekly_chart = None
        self.backend = backend


    def start_chart_manager(self) -> list:
        """
        Class method that reads the counter value and proccedes with the next proccess.
        if first time loading the charts the message codes will be returned 
        and start inicialising the charts.
        """
       #self.counter_diagram_func +=1

        if self.counter_diagram_func < 2:
            self.day_to_day_chart = self.initialize_day_to_day_chart()
            self.weekly_chart = self.initialize_weekly_chart()
         

    def get_charts(self):
        """
        Returns the objects of the charts
        """
        self.counter_diagram_func += 1

        if self.counter_diagram_func < 2:
            data = [CHART_FIRST_LOAD,self.day_to_day_chart,self.weekly_chart]
            return data
        
        elif self.counter_diagram_func > 2:
            _data_ = [CHART_RELOAD,None,None]

            return _data_
     
    def initialize_day_to_day_chart(self):
        """
        Function to create and manage day to day chart.
        """
        
        # Fetch new data from database everytime the method is called 
        __internal_user_database_data__ = self.backend.get_data_for_day_to_day_chart()

        # Check wether the chache for this chart is updatet or no. 
        if self.internal_chart_chache["day_to_day"] is not None:
            user_chart_db_data = __internal_user_database_data__
            cached_chart_data = self.internal_chart_chache["day_to_day"][3]
        else:
           pass

        # Arange the dimensions and positions of the diagrams, make the metadata ready for the chart to show.
        if __internal_user_database_data__ is not None:

            _values_ = [0] * len( self.day_to_day_chart_categories)
            _values_[:len(__internal_user_database_data__)] = __internal_user_database_data__
            x_positions = np.arange(len( self.day_to_day_chart_categories)) * (self.bar_width + self.gap_ratio)
        else:
           __internal_user_database_data__ = []
        
        # Creates the matplotlib object.
        if all(value == 0.0 for value in __internal_user_database_data__):
            return DAY_TO_DAY_CHART_EMPTY # Returnes a message code to the main module to procceed with the next action when there is no data.
        else:
            if self.internal_chart_chache["day_to_day"] is None:
                chart_width = self.scaler.scale_w(7) 
                chart_height = 45
                fig, ax = plt.subplots(figsize=(chart_width, chart_height))
                bars = ax.bar(x_positions, _values_, width=self.bar_width, color='white', edgecolor='#6495ED')
                ax.set_ylim(0, 100)
                ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f'{int(y)}%'))
                ax.set_xticks(x_positions)
                ax.set_xticklabels( self.day_to_day_chart_categories,fontdict={"family": "Garamond", "size": 13})
                ax.set_title("Daily Report")
                ax.set_facecolor('#6495ED')
                ax.grid(visible=True,axis='y',color='#A9C6E8',linestyle='-',linewidth=1,alpha=0.7)
                fig.set_facecolor('#6495ED')

                # Caches a instance of the chart for faster loading 
                self.internal_chart_chache["day_to_day"] = (fig, ax,bars, _values_) 
            else:
                # Checks if the saved instance is up to date to load.
                if cached_chart_data != user_chart_db_data:
                    fig, ax, bars, old_data = self.internal_chart_chache["day_to_day"]
                    ax.clear()
                    bars = ax.bar(x_positions, user_chart_db_data, width=self.bar_width, color='white', edgecolor='#6495ED')
                    ax.set_ylim(0, 100)
                    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f'{int(y)}%'))
                    ax.set_xticks(x_positions)
                    ax.set_xticklabels( self.day_to_day_chart_categories)
                    ax.set_title("Daily Report")
                    ax.set_facecolor('#6495ED')
                    ax.grid(visible=True, axis='y', color='#A9C6E8', linestyle='-', linewidth=1, alpha=0.7)
                    fig.set_facecolor('#6495ED')

                    # Updates the chache with the new data.
                    self.internal_chart_chache["day_to_day"] = (fig, ax, bars, user_chart_db_data)
            
            # Extract values for tooltip
            T_fig,T_ax, T_bars, T_values = self.internal_chart_chache["day_to_day"]
            cached_chart_data = self.internal_chart_chache["day_to_day"][3]
            
            canvas = FigureCanvasTkAgg(fig, master=self.master)
            canvas.draw()
            chart_to_tk = canvas.get_tk_widget()

            # Connect the live hovering effect with the chart in order to create the tooltip.
            canvas.mpl_connect(
                "motion_notify_event",
                lambda e: self.chart_tooltip(e, chart_to_tk,T_bars, self.day_to_day_chart_categories,T_values)
            )
            plt.close()

            # Return the tk object of the chart back to Homepage main interface script
            return chart_to_tk

    def initialize_weekly_chart(self):
        """
        Function to create and manage weekly chart.
        """
        # Fetch new data from database everytime the method is called 
        __internal_user_database_data__ = self.backend.get_data_for_weekly_chart()


        # Check wether the chache for this chart is updatet or no. 
        if self.internal_chart_chache["weekly_report"] is not None:
            user_chart_db_data = []
            for i in range(len(__internal_user_database_data__)):
                for j in range(len(__internal_user_database_data__[i])):
                    if j == 2:
                        user_chart_db_data.append(__internal_user_database_data__[i][j])
          
            chached_chart_data = self.internal_chart_chache["weekly_report"][3]

        else:
            pass
        
        # Creates the matplotlib object.
        if all(x == [None, None, 0.0] for x in __internal_user_database_data__):
            return WEEKLY_CHART_EMPTY # Returnes a message code to the main module to procceed with the next action when there is no data.
        
        else:
            # Filters the data that comes from the database
            indexes_to_remove = [
                i for i, x in enumerate(__internal_user_database_data__)
                if x == [None, None, 0.0]
            ]
            print(indexes_to_remove)
            for i in reversed(indexes_to_remove):
                __internal_user_database_data__.pop(i)

            # Defines the categories for each weekly diagram
            week_categories = [format_week_range(r[0], r[1]) for r in __internal_user_database_data__]
            values = [r[2] for r in __internal_user_database_data__]
            x_positions = list(range(len(values)))
    
            if self.internal_chart_chache["weekly_report"] is None:
                fig, ax = plt.subplots(figsize=(self.chart_width, self.chart_height))
                bars = ax.bar(x_positions, values, width=self.bar_width+0.2, color='white', edgecolor='#6495ED')
                ax.set_ylim(0, 100)
                ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f'{int(y)}%'))
                ax.set_xticks(x_positions)
                ax.set_xticklabels(week_categories,fontdict={"family": "Garamond", "size": 11})
                ax.set_title("Weekly Report")
                ax.set_facecolor('#6495ED')
                ax.grid(visible=True,axis='y',color='#A9C6E8',linestyle='-',linewidth=1,alpha=0.7)
                fig.set_facecolor("#6495ED")

                if len(values) == 1:
                    ax.set_xlim(-0.4, 0.4) 
                else:
                    ax.set_xlim(-0.3, len(values) - 0.4)

                # Caches a instance of the chart for faster loading 
                self.internal_chart_chache["weekly_report"] = (fig, ax,bars, week_categories, values)
            else:

                # Checks if the saved instance is up to date to load.
                if  chached_chart_data != __internal_user_database_data__:
                    fig , ax, bars,old_data,old_data_2 = self.internal_chart_chache["weekly_report"]
                    ax.clear()
                    bars = ax.bar(x_positions,__internal_user_database_data__ , width=self.bar_width+0.2, color='white', edgecolor='#6495ED')
                    ax.set_ylim(0,100)
                    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f'{int(y)}%'))
                    ax.set_xticks(x_positions)
                    ax.set_xticklabels(week_categories)
                    ax.set_title("Weekly Report")
                    ax.set_facecolor('#6495ED')
                    ax.grid(visible=True,axis='y',color='#A9C6E8',linestyle='-',linewidth=1,alpha=0.7)
                    fig.set_facecolor("#6495ED")
                    self.internal_chart_chache["weekly_report"] = (fig,ax,bars,week_categories,__internal_user_database_data__)

                    if len(values) == 1:
                        ax.set_xlim(-0.4, 0.4) 
                    else:
                        ax.set_xlim(-0.3, len(values) - 0.4)
            
            fig, ax,bars,week_categories ,values = self.internal_chart_chache["weekly_report"]
            chached_chart_data = self.internal_chart_chache["weekly_report"][3]

            # Connect the live hovering effect with the chart in order to create the tooltip.
            canvas = FigureCanvasTkAgg(fig, master=self.master)
            canvas.draw()
            chart_to_tk = canvas.get_tk_widget()
            canvas.mpl_connect("motion_notify_event", lambda e: self.chart_tooltip(e,chart_to_tk, bars, week_categories, values))

            plt.close()

            # Return the tk object of the chart back to Homepage main interface script
            return chart_to_tk

    def chart_tooltip(self,event,master,t_bars,t_categories,t_values):
        """
        Tooltip function.Communicates with the tooltip module made for the charts.
        The reason it does not just create the tooltip object is beacuse it needs to get the first event
        from the bars themselves.Then it calculates x and y reversed 

        Ex: 
            y_relative_to_frame = event.y
            flipped_y = frame_height - y_relative_to_frame

        Developed this way beacuse this python gui event had a bug where if mouse position was on top of 
        the bar tooltip would show on the bottom of the bar. 
        I mathematicly reversed the event coordinates to match the visual effect so the tooltip would follow the mouse 
        inside the bar.
        """
        

        if event.inaxes:
                for rect, category, value in zip(t_bars, t_categories, t_values):
                    contains, _ = rect.contains(event)
                    if contains:
                        if self.tooltip is None:
                            self.tooltip = CTkToolTip_Chart_Version(widget=master,border_color="white",text_size=self.scaler.scale_font(15))

                        x_root = master.winfo_rootx() + event.x
                        y_relative_to_frame = event.y
                        frame_height = master.winfo_height()
                        
                        flipped_y = frame_height - y_relative_to_frame
                        y_root = master.winfo_rooty() + flipped_y
                        self.tooltip.show(f"{category} : {value}%", x_root, y_root)
                        return
        try:
            self.tooltip.hide()
        except AttributeError:
            pass
        