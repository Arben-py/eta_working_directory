    #-Expense Tracker Application Backend system.
    #-Developed by:Arben Bajrami

import json
import os
import token
from turtle import st
from urllib import response
from Utilities.constants import *
from datetime import datetime,timedelta, timezone
from typing import Union
from Utilities.notifications import Send_Notification
from datetime import date
import time
from Utilities.ETA_helpers import resource_path
from Database import queries
import bcrypt 
import re
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import requests
import smtplib
import secrets 
import keyring 
import hashlib



#- Notice!
#- Some functions in this module may appear unnecessary or even useless.
#- However, in my opinion, they help simplify future major updates,
#- improve code maintainability, and make debugging easier.
#-
#- Please respect this design decision.
#-
#- Thank you!

class ExpenseTrackerBackend:
    """
    Backend module to manage data validation , data proccessing for the main app.
    """
    def __init__(self,_logout_callback_) -> None:

        # Defining class parameters...
        self.user_id = None
        #self.session_file = resource_path("UserData\\Expense_Tracker_session_file.json")
        self._logout_callback_ = _logout_callback_

    def logout_user(self) -> None:
        """
        Function to log out user.
        """
        self._logout_callback_()
        self.end_user_session()


    def log_user_into_account(self,
        username:str,password:str,remember_me_var:bool) -> int|list:
        """
        Function to log user in a already existing account.
        This function checks if user exists validates the provided data to make sure theyre loggin in secure

        this function recives a dict type.

            data = {
                "User ID":_user_id,
                "Stored Hash Password":password[0]
            }

        """
        data = queries.fetch_existing_password(username)

        if isinstance(data,dict):
            if data["Stored Hash Password"]:
                stored_hashed_password = data["Stored Hash Password"] 
                if self.check_password(password.encode('utf-8'), stored_hashed_password): 
                    queries.update_login_time(username)
                    if remember_me_var is True:
                        self.user_id = data["User ID"]
                        self.create_user_session()
                        
                    
                    else:
                        _data = {
                            "User ID":data["User ID"],
                            "Response Code":LOGIN_SUCCESS
                        }
                        Send_Notification(LOGIN_SUCCESS)
                        return _data
                    
                    Send_Notification(LOGIN_SUCCESS)
                    return LOGIN_SUCCESS
                else:
                    return INCORRECT_DATA
            
        else:
            return USER_NOT_FOUND
    
    def check_password(self,password:str,hashed_password:bytes) -> bool:
        """
        Checks Password format.
        """
        return bcrypt.checkpw(password, hashed_password)
    
    def restore_user_session(self):
        """
        Function to restore the existing user session if there is any.
        """
        token = keyring.get_password(APP_NAME, "session_token")
        if not token:
            return None
        
        hashed_token = self.__hash_session_token__(token)
        row = queries.fetch_user_session(hashed_token)

        if not row:
            return None
        
        # [ user_id , expires -> iso format saved as str ]
        user_id, expires_at = row

        if datetime.fromisoformat(expires_at) < datetime.now(timezone.utc):
            self.end_user_session()
            return None
        return user_id

    def create_user_session(self) -> None:
        """
        Function to create a session file for user accounts.
        """
        token = secrets.token_urlsafe(32)
        expires = datetime.now(timezone.utc) + timedelta(days=SESSION_DAYS)
        
        #-Prepare data before updating the database.
        _expires = expires.isoformat()
        hashed_token = self.__hash_session_token__(token)

        print(self.user_id)
        response_bool = queries.update_user_session(self.user_id,_expires,hashed_token)

        if response_bool:
            keyring.set_password(APP_NAME, "session_token", token)

    def end_user_session(self):
        """
        Function to delete user session on log out.
        """

        token = keyring.get_password(APP_NAME, "session_token")
        if token:

            response_bool = queries.update_user_session(self.user_id,None,None)
            if response_bool is False:

                try:
                    keyring.delete_password(APP_NAME, "session_token")
                except keyring.errors.PasswordDeleteError:
                    pass

    
    def __hash_session_token__(self,token:str) -> str:
        """
        Function to hash session token before storing into database.
        """
        return hashlib.sha256(token.encode()).hexdigest()

    def sign_user_into_account(
                    self,
                # Child specific requirements
                    parent_id: int|None = None,
                    birthday:str|None = None, 

                # Adult specific requirements
                    income:str|None = None,
                    currency_of_income:str|None = None,
                    starting_balance:str|None = None,
                    balance_currency:str|None = None,

                # Basic account data
                    role:str = None,
                    username:str = None,
                    email:str = None,
                    hashed_pass:bytes = None,
                    remember_bool:bool = None
        ) -> dict:
        """
        Function to sign users into new accounts.
        """

        if role == "Adult":
            try:
                income = float(income)
                starting_balance = float(starting_balance)
            except ValueError:
                return INVALID_DATA_FORMAT

            response = queries.insert_user(username=username,
                                        hashed_pass=hashed_pass,
                                        email=email,
                                        income=income,
                                        currency_of_income=currency_of_income,
                                        starting_balance=starting_balance,
                                        current_balance=starting_balance,
                                        currency_of_balance=balance_currency,
                                        role=role,
                                        )
            self.user_id = queries.fetch_user_id(username)

            if response is True and isinstance(self.user_id,int):
                if remember_bool is True:
                    self.create_user_session()

                Send_Notification(SIGN_UP_SUCCESS)
            
            
            data = {
                "User ID":self.user_id,
                "Response code":SIGN_UP_SUCCESS
            }

            return data

        elif role == "Child":
            try:
                parent_id = int(parent_id)
            except ValueError:
                return INVALID_ID

            try:
                birthday = datetime.strptime(birthday, "%Y-%m-%d").date()
            except ValueError:
                return INVALID_DATA_FORMAT
            queries.insert_user(username=username,
                                hashed_pass=hashed_pass,
                                email=email,
                                parent_id=parent_id,
                                birthday=birthday,
                                role=role)

    def hash_password(self,password:str) -> bytes:
        """
        Hashes the given parameter (password)
        """
        salt = bcrypt.gensalt()
        hashed_pass = bcrypt.hashpw(password.encode('utf-8'),salt)
        return hashed_pass

    def is_valid_email(self,email:str) -> bool:
        """
        Checks if the email provided is a valid forat
        """
        email_regex = r"(^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$)"
        return re.match(email_regex, email) is not None

    def Search_email(self,email:str) -> str|None:
        """
        Looks in the database if the email provided in sign up is 
        used in another account.
        """
        data = queries.check_existing_email(email)
        return data

    def Search_username(self,username:str) -> bool:
        """
        Looks in the database if the username provided in signup is used in another account.
        """
        data = None # query function 
        return data

    def get_recovery_email(self,username) -> str:
        """
        Function to get the recovery email from database.
        """
        data = queries.account_email(username)
        return data
    
    def send_recovery_email(self,backend_data) -> int|list:
        """
        Function to send a recovery account email.
        """

        username = backend_data["username"]

        response = requests.post("http://127.0.0.1:5000/api/reset_password", json=backend_data)
        print("Status Code:", response.status_code)
        print("Response Text:", response.text)

        reciver_email = self.get_recovery_email(username)
        sender_email = "itit3327@gmail.com"
        subject = "Password recovery email"
        body = f"""
        Hi {username},

        We received a request to reset your password for your Expense Tracker App account. If you made this request, please click the Link below to reset the password:

        http://127.0.0.1:5000/reset_password

        This link will expire in 24 hours for your security. If you didn't request a password reset, please ignore this email or contact our support team immediately at Support_Team@gmail.com.

        Thank you for using Expense Tracker App.

        Best regards,
        The Expense Tracker App Team"""

        try:
            msg = MIMEMultipart()
            msg["From"] = sender_email
            msg["To"] = reciver_email
            msg["Subject"] = subject
            msg.attach(MIMEText(body, "plain"))

            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender_email, "tzyj mplj yeip ithq")
            server.sendmail(sender_email, reciver_email, msg.as_string())
            server.quit()

            return EMAIL_DELIVERED

        except smtplib.SMTPException as e:
            return EMAIL_FAILED 
        
    def initialise_main_app(self,_user_id_:int=None) -> Union[list,int]:
        """
        Function to start the main application.
        Main application requires some basic data to proceed with opening homepage and 
        the other interfaces.In case there is a session saved from a specific user
        the app uses the session data to log the user diretly into their account.
        """
        #-Checks if the parameterd user id is a int or None
        if isinstance(_user_id_,int):
            self.user_id = _user_id_

            
        #-Checks if the class argument user_id is a int or None
        if isinstance(self.user_id,int):
            username = queries.fetch_username(self.user_id)
        

            if username:
                data = [username,USER_FOUND]
                return data
            else:
                return USER_NOT_FOUND
            
    def get_pf_user_data(self) -> Union[list,int]:
        """
        Function to fetch  from database data for pending frame in homepage interface.
        collects all pending proccesses from the user account database 
        for an overview of the activity of the user.
        Must check the format of these datas before returning them into frontend codebase.
        """
        user_pending_tasks = queries.fetch_pending_tasks(self.user_id)

        if all(value == 0 for value in user_pending_tasks.values()):
            user_pending_tasks = None
            return DATA_NOT_FOUND
        else:
            data = [DATA_FOUND,user_pending_tasks]
            return data



    def get_re_user_data(self) -> Union[list,int]:
        """
        Function to fetch from database data for recent expenses frame in homepage interface.
        collects 5 newest expenses from the user account database 
        for an overview of the financial activity of the user.
        Must check the format of these datas before returning them into fronted codebase
        """
        processed = []
        user_recent_expenses = queries.fetch_recent_expenses(self.user_id)
        

        if user_recent_expenses is None or not user_recent_expenses:
            return DATA_NOT_FOUND
        
        elif isinstance(user_recent_expenses,list):

            # Iterates inside the matrix to count the number of rows
            for i in range(len(user_recent_expenses)):

                # Iterates to the matrixes cells to find index 4
                for j in range(len(user_recent_expenses[i])):
                    if j == 4:
                        # After it finds index 4 it removes it beacuse it is used only for the sorting of the expenses.
                        dt_str = user_recent_expenses[i][j]
                        dt = datetime.strptime(dt_str, "%Y-%m-%d %H:%M:%S")
                        display_row = user_recent_expenses[i][:j] # This is the data that will be shown...
                        processed.append((dt, display_row))

                    # sort newest → oldest
            processed.sort(key=lambda x: x[0], reverse=True)
            processed = processed[:5]
        
            data = [DATA_FOUND,processed]
            return data

    def validate_new_expense_request(self,
            _subject: str,
            _merchant: str,
            _date: str,
            _amount: int | float,
            _currency: str,
            _category: str,
            _description: str,
            _current_time:str,
            _status:str) -> int:
        """
        Function to validate the new expense request data provided by the user.
        must perform a type check so the app is secure what is going in and out. 
        """
        
        if _status == "Pending":

            #-proceed with database calls.
            queries.insert_new_expense_in_database(
                self.user_id,
                _subject,
                _merchant,
                _date,
                _current_time,
                _amount,
                _currency,
                _category,
                _description,
                _status
                            )
                
            Send_Notification(EXPENSE_REQUESTED_SUCCESFULLY)
            return EXPENSE_REQUESTED_SUCCESFULLY
            
        elif _status == "Hidden":
            queries.insert_new_expense_in_database(
                self.user_id,
                _subject,
                _merchant,
                _date,
                _current_time,
                _amount,
                _currency,
                _category,
                _description,
                _status
            )
                
            Send_Notification(HIDDEN_EXPENSE_REQUESTED_SUCCESFULLY)
            return HIDDEN_EXPENSE_REQUESTED_SUCCESFULLY

    def get_user_profile(self) -> dict:
        """
        Function to fetch user profile information from local database.

            Structure of dict = {
            "Username":username_email[0],
            "Email":username_email[1],
            "Id":user_id,
            "Role":user_role[0],
            "Income":_income,
            "Balance":_balance,
            "Joined":_joined
        }

        """
        data = queries.fetch_data_for_user_profile(self.user_id)
        return data

    def get_user_expense_history(self) -> list:
        """
        Function to fetch expense history from database.
        """
        rows = queries.fetch_user_expense_history(self.user_id)
        return rows
    
    def get_expense_details_data(self,expense_id) -> list:
        """
        Function to fetch expense details data from database.
        """
        data = queries.fetch_data_for_expense_history_details(expense_id,self.user_id)
        return data
    
    def get_user_approvals_history(self) -> list:
        """
        Function to fetch approvals history data from database.
        """
        data = queries.fetch_expense_for_approval(self.user_id)
        return data
    
    def get_user_approvals_details(self,expense_id) -> list:
        """
        Function to fetch detailed info to approve an expense
        """
        data = queries.fetch_expense_for_approval_details(expense_id,self.user_id)
        return data 
    
    def get_data_for_day_to_day_chart(self) -> list:
        """
        Function to fetch  day to day chart values from database
        """
        data = queries.fetch_day_to_day_chart_data(self.user_id)
        return data

    def get_data_for_weekly_chart(self) -> list:
        """
        Function to fetch weekly chart values from database.
        """
        data = queries.fetch_data_for_weekly_chart(self.user_id)
        return data
    
    def get_finance_user_data(self,expense_id) -> dict:
        """
        Function to fetch user balance information
        """
        data = queries.fetch_balance_amount_data(self.user_id,expense_id)
        return data

    def check_currencies(self,expense_id:int) -> Union[list,int]:
        """
        Function to check if the currencies match or not. 
        If they do not match the app will convert it from the saved currencies 
        in a json file.

        Structure of the dict returned from the database

                "Starting balance":balance_data[0],
                "Current balance":balance_data[1],
                "Currency of current balance":balance_data[2],
                "Expense amount":amount_data[0],
                "Currency of amount":amount_data[1],
        """

        _balance_amount_info = self.get_finance_user_data(expense_id)

        # The balance that user first entered when created the account
        # This balance will change when user wants to update the current balance on profile interface.
        user_starting_balance = _balance_amount_info["Starting balance"]

        # The balance user already has. this is the balance the user sees but
        # all calculations are made with starting balance.
        user_current_balance = _balance_amount_info["Current balance"]

        # Currency of current and starting balance
        user_balance_currency = _balance_amount_info["Currency of current balance"]
        user_expense_cost = _balance_amount_info["Expense amount"]
        user_expense_currency = _balance_amount_info["Currency of amount"]

        if isinstance(user_current_balance,(int,float)) and user_balance_currency:

            if user_expense_currency != user_balance_currency:
                print("Currency does not match!")
                

                # Using a try-except block to handle exceptions caused by file corruption
                # or unexpected file removal.

                try:
                    with open(resource_path("UserData\\currency_rates.json"),"r") as file:
                        exchange_rates = json.load(file)

                    # Define converting routes from -> to 
                    from_currency_to_convert = user_expense_currency
                    to_currency_to_convert = user_balance_currency

                
                    # Gets rates from a json file 
                    rate = exchange_rates.get(from_currency_to_convert, {}).get(to_currency_to_convert)
                    if rate is None:
                        return None # At the moment stays none but i will change it into a response error.
                    
                    converted_amount = round(user_expense_cost * rate, 2)
                    print(f"{user_expense_cost} {from_currency_to_convert} = {converted_amount} {to_currency_to_convert}")

                except (FileNotFoundError,FileExistsError)as e:
                    print(f"Error converting currency: {e}")

                converted_user_expense_cost = converted_amount
            else:
                converted_user_expense_cost = user_expense_cost

            # Returns the converted cost of the expense , starting user balance and current balance.
            # no currency value is returned beacuse these numbers are converted to the same currency.
            return [converted_user_expense_cost,user_starting_balance,user_current_balance]

    
    def handle_approve_expense_request(self,expense_id,callback) -> int:
        """
        Function to handle approving a user expense request.
        """

        get_finace_information = self.check_currencies(expense_id)

        # Extract values from list
        _converted_expense_cost = get_finace_information[0]
        _starting_balance = get_finace_information[1]
        _current_balance = get_finace_information[2]

        _percentage_spendet = (_converted_expense_cost / _starting_balance) * 100


        if _converted_expense_cost > _current_balance:
            return INSUFFICIENT_BALANCE
        
        #-If expense is 70% or greater of current balance application requires action from user in order to procced.
        elif _percentage_spendet > 70:
            confirm_action = callback(_percentage_spendet) # --> Callback function to show messagebox of the action required.
            if confirm_action:

                # Define new values 
                status = "Approved"
                _new_current_balance = _current_balance - _converted_expense_cost
                print(_new_current_balance)

                # Catch the new status timing for database record
                status_date_change = date.today().strftime("%Y-%m-%d")
                status_time_change = time.strftime("%H:%M:%S")

                # Upload data in database
                queries.update_expense_in_database(_new_current_balance,self.user_id,status,expense_id,status_time_change,status_date_change,_percentage_spendet)

                # Send winotify notification.
                Send_Notification(EXPENSE_APPROVED_SUCCESSFULLY)
                return EXPENSE_APPROVED_SUCCESSFULLY                

            else:
                return
        
        else:

            # Define new values 
            status = "Approved"
            _new_current_balance = _current_balance - _converted_expense_cost

            # Catch the new status timing for database record
            status_date_change = date.today().strftime("%Y-%m-%d")
            status_time_change = time.strftime("%H:%M:%S")

            # Upload data in database
            queries.update_expense_in_database(_new_current_balance,self.user_id,status,expense_id,status_time_change,status_date_change,_percentage_spendet)

            # Send winotify notification.
            Send_Notification(EXPENSE_APPROVED_SUCCESSFULLY)
            return EXPENSE_APPROVED_SUCCESSFULLY                
        


    def handle_decline_expense_request(self,expense_id) -> int:
        """
        Function to handle declining a user expense request.
        """    
        status_date_change = date.today().strftime("%Y-%m-%d")
        status_time_change = time.strftime("%H:%M:%S")
        status = "Declined"

        # change expense status in database
        queries.update_expense_in_database(None,self.user_id,status,expense_id,status_time_change,status_date_change,None)
        Send_Notification(EXPENSE_DECLINED_SUCCESSFULLY)

        return EXPENSE_DECLINED_SUCCESSFULLY

