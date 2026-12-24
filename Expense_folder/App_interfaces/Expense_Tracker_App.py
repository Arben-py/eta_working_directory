"""
Expense Tracker App made by a solo developer 
App version at the moment is 1.2 and it is still under development.

Author:Arben Bajrami 
Age:17                        
                this project might take 2 years to finish beacuse of the fact that i like to work alone


    
IMPORTANT = There is no need for threading if the interfaces artitecture si thought carefully when writing it.
            The instances of each interface or script for whatever purpuse it has if it will be used in diffent parts of the app
            it must be declared as GLOBAL... until further notice tonight is off.
                


  """
import customtkinter as ctk 
import tkinter
from __widgets__._tooltip_ import CTkToolTip
import sys
from Utilities.responsive import Responsive
from Utilities.ETA_helpers import *
from Utilities.constants import USER_FOUND,USER_NOT_FOUND
from App_interfaces.Expense_Tracker_Homepage import ExpenseTrackerHomepage
from App_interfaces.Expense_Tracker_Expense_History import ExpenseTrackerHistory
from App_interfaces.Expense_Tracker_Approvals import ExpenseTrackerApprovals
from App_interfaces.Expense_Tracker_User_Profile import ExpenseTrackerUserProfile
from App_interfaces.Expense_Tracker_App_Backend import ExpenseTrackerBackend as Backend



ctk.deactivate_automatic_dpi_awareness = True

base = os.path.dirname(os.path.dirname(sys.executable))
session_file = os.path.join(
    base,
    "Login",
    "Expense_Tracker_session_file.json"
)

__user_new_expense_draft_data__ = "draft.json"


def get_startup_data(window_manager:tkinter.Tk,backend:Backend,icon_manager:object,id:int = None):
    global username

    import time

   
    response_code = backend.initialise_main_app(id)

    username = response_code[0]

    if USER_FOUND in response_code:
        time.sleep(2)
        expense_tracker_main_window(backend,window_manager,icon_manager)
    
    elif response_code == USER_NOT_FOUND:
        print("There was no user found with the id provided from the source.")
        sys.exit()


def expense_tracker_main_window(backend,master,icon_manager):
    global parent_frame ,User_profile,Homepage,Expense_history,Approvals,current_page, sidebar_header,main_frame_width,window,home_button,expenses_button,approvals_button,trips_button,support_button,settings_button,w

    #-Create main Window
    window = ctk.CTkToplevel(master)
    window.withdraw()

    window.state("zoomed")

    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()


    #window.geometry(f"{screen_width}x{screen_height}-10-10")
    window.title("Expense Tracker App | Homepage")
   
    window.wm_protocol("WM_DELETE_WINDOW",lambda:_destroy(master))
    window.update_idletasks()
    window.update()

   
    #-Define responsive class
    w = Responsive(window)
    
    window.iconbitmap(resource_path("assets\\App_icon\\Expense_icon.ico"))
    
    #-Initialises images used in this window
    icon_manager.expense_tracker_images()

    window.deiconify()
    #-Home button icon
    _normal_home_img = icon_manager.get_image("Main App","Normal_home_icon") 
    _on_hover_home_img = icon_manager.get_image("Main App","On_hover_home_icon") 
    _normal_home_img.configure(size=(w.scale_w(35),w.scale_h(35)))
    _on_hover_home_img.configure(size=(w.scale_w(35),w.scale_h(35)))

    #-Expense History button icon
    _normal_expenses_img = icon_manager.get_image("Main App","Normal_expense_icon")
    _on_hover_expenses_img = icon_manager.get_image("Main App","On_hover_expense_icon")
    _normal_expenses_img.configure(size=(w.scale_w(35),w.scale_h(35)))
    _on_hover_expenses_img.configure(size=(w.scale_w(35),w.scale_h(35)))
    
    #-Trips button icon
    _normal_trips_img = icon_manager.get_image("Main App","Normal_trips_icon")
    _on_hover_trips_img = icon_manager.get_image("Main App","On_hover_trips_icon")
    _normal_trips_img.configure(size=(w.scale_w(40),w.scale_h(40)))
    _on_hover_trips_img.configure(size=(w.scale_w(40),w.scale_h(40)))

    #-Approvals button icon
    _normal_approvals_img = icon_manager.get_image("Main App","Normal_approvals_icon")
    _on_hover_approvals_img = icon_manager.get_image("Main App","On_hover_approvals_icon")
    _normal_approvals_img.configure(size=(w.scale_w(35),w.scale_h(35)))
    _on_hover_approvals_img.configure(size=(w.scale_w(35),w.scale_h(35)))

    #-Settings button icon
    _normal_settings_img = icon_manager.get_image("Main App", "Normal_settings_icon")
    _on_hover_settings_img = icon_manager.get_image("Main App","On_hover_settings_icon")
    _normal_settings_img.configure(size=(w.scale_w(40),w.scale_h(40)))
    _on_hover_settings_img.configure(size=(w.scale_w(40),w.scale_h(40)))

    #-Support button icon 
    _normal_support_img = icon_manager.get_image("Main App","Normal_support_icon")
    _on_hover_support_img = icon_manager.get_image("Main App","On_hover_support_icon")
    _normal_support_img.configure(size=(w.scale_w(35),w.scale_h(35)))
    _on_hover_support_img.configure(size=(w.scale_w(35),w.scale_h(35)))

    #-Default Profile pic 
    _default_profile = icon_manager.get_image("Main App","Default_profile_pic")
    _default_profile.configure(size=(w.scale_w(100),w.scale_h(100)))

    sidebar_width = w.scale_w(350)
           
    side_bar = ctk.CTkFrame(
            window,
            fg_color="blue",
            width=sidebar_width,
            corner_radius=0
        )
    side_bar.pack(side="left",fill='y')
    side_bar.pack_propagate(False)

    
    

    sidebar_header = ctk.CTkLabel(
            side_bar,
            text=f"{username}",
            image=_default_profile,
            compound="top",
            font=("Garamond", w.scale_font(35), "bold"),
            text_color="white",
            fg_color="blue",
            cursor='hand2'
        )
    sidebar_header.pack(pady=w.scale_pady(50))
    sidebar_header.bind("<Button-1>",lambda e:profile_button_click())
    sidebar_header.bind("<Enter>",lambda e: sidebar_header.configure(text_color="#d9d9d9",font=("Garamond",w.scale_font(35),"bold")))
    sidebar_header.bind("<Leave>",lambda e: sidebar_header.configure(text_color="white",font=("Garamond", w.scale_font(35),"bold")))
    CTkToolTip(sidebar_header,message="View Profile",text_size=w.scale_font(15))


    home_button = ctk.CTkButton(
                side_bar,
                image=_normal_home_img,
                text="  Home",
                font=("Helvetica", w.scale_font(26), 'bold'),
                fg_color="blue",
                text_color="#e0efff",
                hover_color="#1e6fe0",
                corner_radius=10,
                anchor="w",
                command=home_button_click
            )
    home_button.pack(fill="x", padx=w.scale_padx(15), pady=w.scale_pady(20))
    home_button.bind("<Enter>",lambda e:focus_in_button(e,home_button,_on_hover_home_img))
    home_button.bind("<Leave>",lambda e:focus_out_button(e,home_button,_normal_home_img))

    expenses_button = ctk.CTkButton(
            side_bar,
            image=_normal_expenses_img,
            text="  Expenses",
            font=("Helvetica", w.scale_font(26), 'bold'),
            fg_color="blue",
            text_color="#e0efff",
            hover_color="#1e6fe0",
            corner_radius=10,
            anchor="w",
            command=expenses_button_click
        )
    expenses_button.pack(fill="x", padx=w.scale_padx(15), pady=w.scale_pady(20))
    expenses_button.bind("<Enter>",lambda e:focus_in_button(e,expenses_button,_on_hover_expenses_img))
    expenses_button.bind("<Leave>",lambda e:focus_out_button(e,expenses_button,_normal_expenses_img))

    trips_button = ctk.CTkButton(
            side_bar,
            image=_normal_trips_img,
            text=" Trips",
            font=("Helvetica",w.scale_font(26), 'bold'),
            fg_color="blue",
            text_color="#e0efff",
            hover_color="#1e6fe0",
            corner_radius=10,
            anchor="w",
            command=trips_button_click
        )
    trips_button.pack(fill="x", padx=w.scale_padx(15), pady=w.scale_pady(20))
    trips_button.bind("<Enter>",lambda e:focus_in_button(e,trips_button,_on_hover_trips_img))
    trips_button.bind("<Leave>",lambda e:focus_out_button(e,trips_button,_normal_trips_img))

    approvals_button = ctk.CTkButton(
            side_bar,
            image=_normal_approvals_img,
            text="  Approvals",
            font=("Helvetica",w.scale_font(26), 'bold'),
            fg_color="blue",
            text_color="#e0efff",
            hover_color="#1e6fe0",
            corner_radius=10,
            anchor="w",
            command=approvals_button_click
        )
    approvals_button.pack(fill="x", padx=w.scale_padx(15), pady=w.scale_pady(20))
    approvals_button.bind("<Enter>",lambda e:focus_in_button(e,approvals_button,_on_hover_approvals_img))
    approvals_button.bind("<Leave>",lambda e:focus_out_button(e,approvals_button,_normal_approvals_img))

    settings_button = ctk.CTkButton(
            side_bar,
            image=_normal_settings_img,
            text="  Settings",
            font=("Helvetica",w.scale_font(26), 'bold'),
            fg_color="blue",
            text_color="#e0efff",
            hover_color="#1e6fe0",
            corner_radius=10,
            anchor="w",
            cursor="hand2",
            command=None
        )
    settings_button.pack(fill="x", padx=w.scale_padx(15), pady=w.scale_pady(20))
    settings_button.bind("<Enter>",lambda e:focus_in_button(e,settings_button,_on_hover_settings_img))
    settings_button.bind("<Leave>",lambda e:focus_out_button(e,settings_button,_normal_settings_img))

    support_button = ctk.CTkButton(
            side_bar,
            image=_normal_support_img,
            text="  Support",
            font=("Helvetica", w.scale_font(26), 'bold'),
            fg_color="blue",
            text_color="#e0efff",
            hover_color="#1e6fe0",
            corner_radius=10,
            anchor="w",
            cursor="hand2",
            command=None
        )
    support_button.pack(fill="x", padx=w.scale_padx(15), pady=w.scale_pady(20))
    support_button.bind("<Enter>",lambda e:focus_in_button(e,support_button,_on_hover_support_img))
    support_button.bind("<Leave>",lambda e:focus_out_button(e,support_button,_normal_support_img))

    main_frame_width = screen_width - sidebar_width

    main_frame = ctk.CTkFrame(
            window,
            fg_color="#0096FF",
            width=main_frame_width,
            corner_radius=0
        )
    main_frame.pack(side="right", fill='both', expand=True)

    parent_frame = ctk.CTkFrame(
            main_frame,
            fg_color="#F0EAD6",
            width=w.scale_w(1350),
            height=w.scale_h(900)
        )
    parent_frame.place(relx=0.5, rely=0.5, anchor="center")
    parent_frame.pack_propagate(False)

    side_bar.update_idletasks()

    Homepage = ExpenseTrackerHomepage(window,parent_frame=parent_frame,scaler=w,backend=backend,icon_manager=icon_manager)
    Expense_history = ExpenseTrackerHistory(window,parent_frame,w,backend,icon_manager)
    Approvals = ExpenseTrackerApprovals(window,parent_frame,w,backend,icon_manager)
    User_profile = ExpenseTrackerUserProfile(window,parent_frame,w,backend,icon_manager)

    window.after(200,Homepage.initialise_homepage)
    current_page = Homepage.get_current_interface()

   
def _destroy(master):
    master.destroy()
    sys.exit()
    

# Do not remove this line beacuse it holds very important code (i have backup anyway but....)
"""
def save_in_database():

    subject = subject_entry.get()
    merchant = merchant_entry.get()
    date = date_entry.get()
    currency = currency_menu.get()
    category = category_menu.get()
    description = description_entry.get("1.0","end").strip()
    current_time = time.strftime("%H:%M:%S")
    user_id = id_store[0]
    value_0 = checkbox_0_var.get()
    value_1 = checkbox_1_var.get()

    if not subject.strip():
        messagebox.showerror("Error","Subject cannot be empty!")
        return 
    
    if not merchant.strip():
        messagebox.showerror("Error","Merchant cannot be empty!")
        merchant_entry.focus_set()
        return
    
    if not date:
        messagebox.showerror("Error","Date connot be empty!")
        date_entry.focus_set()
        return
    
    try:
        amount = float(amount_entry.get().strip())

    except ValueError:
        messagebox.showerror("Error", "Amount must be a number!")
        amount_entry.delete(0, ctk.END)
        amount_entry.focus_set()
        return
    
    if currency in ["", None, "Currency"]:
        messagebox.showerror("Error","Please select amount currency!")
        return
    
    if category in ["", None, "Type"]:
        messagebox.showerror("Error","Please choose expense category!")
        return

    if not description or description.isspace():
        messagebox.showerror("Error","Description cannot be empty!")
        return

    if value_0 == 1:
        status = 'Pending'

        app_database_code.insert_new_expense_in_database(
            user_id,
            subject,
            merchant,
            date,
            current_time,
            amount,
            currency,
            category,
            description,
            status
    )

        subject_entry.delete(0,ctk.END)
        merchant_entry.delete(0,ctk.END)
        amount_entry.delete(0,ctk.END)
        currency_menu.set("Currency")
        category_menu.set("Type")
        description_entry.delete("1.0","end")
        description_entry.insert("1.0","Enter Description")
        expense_checkbox_0.deselect()
        expense_checkbox_1.deselect()

        toast = Notification(app_id="Expense Tracker App",
                         title="Expense Requesting",
                         msg="Expense Requested Successfully!",
                         duration="short")
        toast.set_audio(audio.SMS, loop=False)
        toast.show()

        if os.path.exists(__user_new_expense_draft_data__):
                os.remove(__user_new_expense_draft_data__)  
                print("File deleted successfully.")
        else:
                print("File does not exist.")
  
    elif value_1 == 1:
        action = messagebox.askyesno("Warning","Are you sure you want to Hide this Expense ?")
        if action:
            status = 'Hidden'
       
            app_database_code.insert_new_expense_in_database(
                user_id,
                subject,
                merchant,
                date,
                current_time,
                amount,
                currency,
                category,
                description,
                status
                
            )

            subject_entry.delete(0,ctk.END)
            merchant_entry.delete(0,ctk.END)
            amount_entry.delete(0,ctk.END)
            currency_menu.set("Currency")
            category_menu.set("Type")
            description_entry.delete("1.0","end")
            description_entry.insert("1.0","Enter Description")
            expense_checkbox_0.deselect()
            expense_checkbox_1.deselect()

            toast = Notification(app_id="Expense Tracker App",
                         title="Expense Requesting",
                         msg="Expense Requested Successfully!\nThis Expense Is Hidden.",
                         duration="short")
            toast.set_audio(audio.SMS, loop=False)
            toast.show()

            if os.path.exists(__user_new_expense_draft_data__):
                    os.remove(__user_new_expense_draft_data__)  

        else:

            subject_entry.delete(0,ctk.END)
            merchant_entry.delete(0,ctk.END)
            amount_entry.delete(0,ctk.END)
            currency_menu.set("Currency")
            category_menu.set("Type")
            description_entry.delete("1.0","end")
            description_entry.insert("1.0","Enter Description")
            expense_checkbox_0.deselect()
            expense_checkbox_1.deselect()

            return
    else:
        messagebox.showwarning("Action Required!","Please check one of the checkboxes below!")
        return


def save_drafts():
    draft_data = {}

    subject = subject_entry.get().strip()
    merchant = merchant_entry.get().strip()
    amount = amount_entry.get()
    currency = currency_menu.get()
    category = category_menu.get()
    description = description_entry.get("1.0", "end").strip()
    value_0 = checkbox_0_var.get()
    value_1 = checkbox_1_var.get()

    default_currency = "Currency"
    default_category = "Type"

    draft_data["subject"] = subject if subject else None
    draft_data["merchant"] = merchant if merchant else None
    draft_data["date"] = date if date else None
    draft_data["amount"] = amount if amount else None
    draft_data["currency"] = currency if currency != "Currency" else None
    draft_data["category"] = category if category != "Type" else None
    draft_data["description"] = description if description != "Enter Description" else None
   
    if value_0 == 0 and value_1 == 0:
        draft_data["value_0"] = None
        draft_data["value_1"] = None
    else:
        draft_data["value_0"] = value_0
        draft_data["value_1"] = value_1

   
    if all(value is None for value in draft_data.values()):
        messagebox.showerror("Expense Error","Draft not saved: All fields are empty!")
    else:
        with open(__user_new_expense_draft_data__, "w") as file:
            json.dump(draft_data, file, indent=4)
       
        subject_entry.delete(0, ctk.END)
        subject_entry.configure(placeholder_text="Enter Subject")

        merchant_entry.delete(0, ctk.END)
        merchant_entry.configure(placeholder_text="Enter Merchant")

        amount_entry.delete(0, ctk.END)
        amount_entry.configure(placeholder_text="Enter Amount")

        currency_menu.set(default_currency)                                   
        category_menu.set(default_category)                                  
        description_entry.delete("1.0", "end")
        description_entry.insert("1.0", "Enter Description")
        expense_checkbox_0.deselect()
        expense_checkbox_1.deselect()

        messagebox.showinfo("Expense Draft","Draft saved Successfully!")
      

def load_draft():
    
    with open(__user_new_expense_draft_data__, "r") as file:
        draft_data = json.load(file)
            
    if draft_data.get("subject") is not None:
        subject_entry.insert(0, draft_data["subject"])
    if draft_data.get("merchant") is not None:
        merchant_entry.insert(0, draft_data["merchant"])
    if draft_data.get("amount") is not None:
        amount_entry.insert(0, draft_data["amount"])  

    if draft_data.get("currency") is not None:
        currency_menu.set(draft_data["currency"])
    if draft_data.get("category") is not None:
        category_menu.set(draft_data["category"])

    if draft_data.get("description") is not None:
        description_entry.delete("1.0", "end")
        description_entry.insert("1.0", draft_data["description"])

    if draft_data.get("value_0") == 1:
        expense_checkbox_0.select()
    else:
        expense_checkbox_1.deselect()

    if draft_data.get("value_1") == 1:
        expense_checkbox_1.select()
    else:
        expense_checkbox_0.deselect()

    





def approve_hide_expense():
    user_id = id_store[0]
    try:
        balance_data , amount_data = app_database_code.get_balance_amount_data(user_id,expense_id)

        amount,currency = amount_data
        
        starting_user_balance,actual_balance,balance_currency = balance_data
    except sqlite3.Error as e:
        print(f"{e}")
        return

    if values[3] in ["Approved \nHidden"]:
        messagebox.showerror("Error","This expense has already been Approved and Hidden!",parent= toplevel_2.container)
        close_toplevel()
        return
    
    if actual_balance and balance_currency:
        if currency != balance_currency:
            with open("currency_rates.json","r") as file:
                exchange_rates = json.load(file)

                from_currency = currency 
                to_currency = balance_currency 

            try:
                rate = exchange_rates.get(from_currency, {}).get(to_currency)
                if rate is None:
                    raise ValueError(f"Exchange rate not found for {from_currency} → {to_currency}")
                
                converted_amount = round(amount * rate, 2)
                print(f"{amount} {from_currency} = {converted_amount} {to_currency}")

            except Exception as e:
                print(f"Error converting currency: {e}")

            amount_to_deduct = converted_amount
        else:
            amount_to_deduct = amount

        if values[3] in ["Approved"]:
            status = "Approved \nHidden"

            toast = Notification(app_id="Expense Tracker App",
                         title="Expense Approval",
                         msg="Expense Approved & Hidden Successfully!",
                         duration="short")
            toast.set_audio(audio.SMS, loop=False)
            toast.show()

            selected_item = approvals_data.selection()
            current_values = approvals_data.item(selected_item[0])["values"]
            updated_values = list(current_values) 
            updated_values[5] = "✅ Approved 🔒"
            approvals_data.item(selected_item[0], values=updated_values)

            current_date = date.today()
            status_change_date = f"{current_date}"
            status_change_time = time.strftime("%H:%M:%S")

            app_database_code.update_expense_in_database(actual_balance,user_id,status,expense_id,status_change_time,status_change_date,None)
            close_toplevel()
            return

        if amount_to_deduct > actual_balance:
            messagebox.showerror("Error","Application does not allow approving Expenses that are larger then the Balance!",parent= toplevel_2.container)
            return
       
        
        if amount_to_deduct < actual_balance:
                status = "Approved \nHidden"
                new_balance = actual_balance - amount_to_deduct
                percentage_spendet = (amount_to_deduct / starting_user_balance) * 100
                toast = Notification(app_id="Expense Tracker App",
                         title="Expense Approval",
                         msg="Expense Approved & Hidden Successfully!",
                         duration="short")
                toast.set_audio(audio.SMS, loop=False)
                toast.show()

                selected_item = approvals_data.selection()
                current_values = approvals_data.item(selected_item[0])["values"]
                updated_values = list(current_values) 
                updated_values[5] = "✅ Approved 🔒"
                approvals_data.item(selected_item[0], values=updated_values)

                current_date = date.today()
                status_change_date = f"{current_date}"
                status_change_time = time.strftime("%H:%M:%S")

                app_database_code.update_expense_in_database(new_balance,user_id,status,expense_id,status_change_time,status_change_date,percentage_spendet)
                close_toplevel()
                return
                
        percentage_spendet = (amount_to_deduct / starting_user_balance) * 100
        if percentage_spendet > 70:
            confirm_1 = messagebox.askyesno("Warning!",f"This expense spends {percentage_spendet:.2f}% of your balance! \nDo you want to Approve & Hide expense?",parent= toplevel_2.container)
            if confirm_1:
                status = "Approved \nHidden"
                new_balance = actual_balance - amount_to_deduct

                toast = Notification(app_id="Expense Tracker App",
                         title="Expense Approval",
                         msg="Expense Approved & Hidden Successfully!",
                         duration="short")
                toast.set_audio(audio.SMS, loop=False)
                toast.show()

                selected_item = approvals_data.selection()
                current_values = approvals_data.item(selected_item[0])["values"]
                updated_values = list(current_values) 
                updated_values[5] = "✅ Approved 🔒"
                approvals_data.item(selected_item[0], values=updated_values)

                current_date = date.today()
                status_change_date = f"{current_date}"
                status_change_time = time.strftime("%H:%M:%S")

                app_database_code.update_expense_in_database(new_balance,user_id,status,expense_id,status_change_time,status_change_date,None)
                close_toplevel()
            else:
                return
        
        else:
            status = "Approved \nHidden"
            new_balance = actual_balance - amount_to_deduct

            percentage_spendet = (amount_to_deduct / starting_user_balance) * 100

            toast = Notification(app_id="Expense Tracker App",
                         title="Expense Approval",
                         msg="Expense Approved & Hidden Successfully!",
                         duration="short")
            toast.set_audio(audio.SMS, loop=False)
            toast.show()

            selected_item = approvals_data.selection()
            current_values = approvals_data.item(selected_item[0])["values"]
            updated_values = list(current_values) 
            updated_values[5] = "✅ Approved 🔒"
            approvals_data.item(selected_item[0], values=updated_values)

            current_date = date.today()
            status_change_date = f"{current_date}"
            status_change_time = time.strftime("%H:%M:%S")

            app_database_code.update_expense_in_database(new_balance,user_id,status,expense_id,status_change_time,status_change_date,None)
            close_toplevel()
            return
"""

def navigate():
    global current_page
    
    if current_page == "Homepage":
        Homepage.initialise_homepage()
    
    elif current_page == "Profile":
        User_profile.initialise_user_profile()
        
    elif current_page == "Expense History":
        Expense_history.initialise_expense_history()

   
    elif current_page == "Trips":
        pass

    elif current_page == "Approvals":
        Approvals.initialise_approvals()

    elif current_page == "Settings":
        pass 

    elif current_page == "Support":
        pass

def profile_button_click():
    global current_page
    if current_page != "Profile":
        current_page = "Profile"
        navigate()
        

def home_button_click():
    global current_page
    if current_page != "Homepage":  
        current_page = "Homepage"
        navigate()

def expenses_button_click():
    global current_page
    if current_page != "Expense History":  
        current_page = "Expense History"
        navigate()

def trips_button_click():
    global current_page 
    if current_page !="Trips":
        current_page = "Trips"
        navigate()

def approvals_button_click():
    global current_page 
    if current_page != "Approvals":
        current_page = "Approvals"
        navigate()

def settings_button_click():
    global current_page
    if current_page != "Settings":
        current_page = "Settings"
        navigate()

def support_button_click():
    global current_page
    if current_page != "Support":
        current_page = "Support"
        navigate()

