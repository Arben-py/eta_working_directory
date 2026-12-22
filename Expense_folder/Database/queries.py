    #-Database queries and transaction manager module
    #-Developed by:Arben Bajrami



from datetime import datetime,date
import time
from Database.__init__db import error_manager
from Utilities.constants import * 
from Utilities.notifications import Send_Notification
import asyncio

# Learning Note:
# This module follows the Functional Programming approach,
# using independent functions rather than a class-based structure.
# This is part of my journey in exploring different programming
# paradigms and understanding when each approach is appropriate.



@error_manager
def fetch_existing_password(
                            connection,
                            username:str
                            ) -> dict|None:
    """
    Function to fetch existing password from database to compare it 
    with the password the user entered when trying to log in.
    """
    cursor = connection.cursor()
    cursor.execute("SELECT password FROM user_authentication WHERE username = ?", (username,))
    password = cursor.fetchone()

    if password is None:
        return None

    _user_id = fetch_user_id(username)
    
    data = {
        "User ID":_user_id,
        "Stored Hash Password":password[0]
    }

    return data


@error_manager
def check_existing_email(connection,email:str) -> str|None: 
    """
    Function to check if the email provided already exists in the database.
    """
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM user_authentication WHERE email = ?",(email,))
    data = cursor.fetchone()

    if data is None:
        return None
        

    email_is_in_database = data[0]

    return email_is_in_database


@error_manager
def update_login_time(connection,username:str) -> None:
    """
    Function to update login time of users.
    """
    current_date = date.today().strftime("%Y-%m-%d")
    current_time = time.strftime("%H:%M:%S")
    

    cursor = connection.cursor()
    cursor.execute(
        "UPDATE user_authentication SET last_logget_in_time = ?, last_logget_in_date = ? WHERE username = ?", (current_time,current_date,username)
        )

@error_manager
def fetch_user_id(connection,username:str) -> int:    
    """
    Function to fetch user id.
    Works for new users and already signet in users
    """

    cursor = connection.cursor()
    cursor.execute("SELECT user_id FROM user_authentication WHERE username = ?",(username,))
    __user_id__ = cursor.fetchone()

    # __user__id__ is a tuple beacuse fetchone returns (data).

    if __user_id__:

        fetched_id = __user_id__[0] 
        cursor.execute("INSERT OR IGNORE INTO weekly_expense_percentages (user_id) VALUES (?)",(fetched_id,))
        cursor.execute("INSERT OR IGNORE INTO weekly_stats (user_id) VALUES (?)",(fetched_id,))
    
        return fetched_id
@error_manager 
def update_user_session(connection,user_id:int,expires:str|None,token:str|None) -> bool:
    """
    Function to update user session table.
    Deletes the old record and inserts the new one
    """    
    
    cursor = connection.cursor()
    cursor.execute("DELETE FROM sessions WHERE user_id = ?", (user_id,))

    if expires is not None and token is not None:
        cursor.execute(
            "INSERT INTO sessions VALUES (?, ?, ?)",
            (token,user_id,expires)
        )
        return True
    return False

@error_manager
def fetch_user_session(connection,token:str) -> list:
    """
    Function to fetch existing user session
    """
    cursor = connection.cursor()
    data = cursor.execute(
            "SELECT user_id, expires_at FROM sessions WHERE token_hash = ?",
            (token,),
        ).fetchone()

    # [ user_id , expires -> iso format saved as str ]
    data = list(data)

    return data    



@error_manager
def account_email(connection,username:str) -> str: 
    """
    Function to fetch user email for sending a recovery email.
    """   
    cursor = connection.cursor()
    cursor.execute("SELECT email FROM user_authentication WHERE username = ?", (username,))
    data = cursor.fetchone()

    account_recovery_email = data[0]

    return account_recovery_email

@error_manager
def insert_user(connection,
            # Basic account reqiurements
                username:str,
                email:str,
                hashed_pass:bytes,
                role:str,

            # Child specific requirements
                parent_id:int|None = None,
                birthday:str|None = None,

            # Adult specific requirements
                income:float|None = None,
                currency_of_income:str|None = None,
                starting_balance:float|None = None,
                current_balance:float|None = None,
                currency_of_balance:str|None = None
                ) -> bool :
    """
    Function to excecute query to insert new users into database.
    """

    account_creation_time = time.strftime("%H:%M:%S")
    account_creation_date = date.today().strftime("%Y-%m-%d")

    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO user_authentication (username, email, password,created_at_time,created_at_date) VALUES (?, ?, ?, ?, ?)",
        (username, email, hashed_pass,account_creation_time,account_creation_date)
    )
    cursor.execute("INSERT INTO  financial_user_data(role,adult_account_id,birthday,income,income_currency,starting_balance,current_balance,balance_currency) VALUES (?,?,?,?,?,?,?,?)",
                   (role, parent_id , birthday , income ,currency_of_income ,starting_balance ,current_balance ,currency_of_balance,))
        

    
    return True
    

@error_manager
def fetch_data_for_user_profile(connection,user_id:int) -> dict:   
        """
        Function to get data for user profile interface.

        Func needs update!!!
        """

        cursor = connection.cursor()

        #-Get username and email 
        cursor.execute("""SELECT username,email,created_at_time,created_at_date FROM user_authentication WHERE user_id = ?""",(user_id,))
        username_email = cursor.fetchone()
        
        #-Get role
        cursor.execute("""SELECT role  FROM  financial_user_data WHERE user_id = ? """,(user_id,))
        user_role = cursor.fetchone()

        #-Get income
        cursor.execute("SELECT income,income_currency FROM  financial_user_data WHERE user_id = ?",(user_id,))
        income = cursor.fetchone()
        

        #-Get balance
        cursor.execute("SELECT current_balance, balance_currency FROM  financial_user_data WHERE user_id = ?",(user_id,))
        balance = cursor.fetchone()

        _balance = f"{balance[0]} {balance[1]}"
        _income = f"{income[0]} {income[1]}"
        _joined = f"{username_email[2]} | {username_email[3]}"

        #-Pack data into a dict
        data = {
            "Username":username_email[0],
            "Email":username_email[1],
            "Id":user_id,
            "Role":user_role[0],
            "Income":_income,
            "Balance":_balance,
            "Joined":_joined
            
        }

        return data


@error_manager
def insert_new_expense_in_database(connection,
            user_id:int,
            subject:str,
            merchant:str,
            date:str,
            current_time:str,
            amount:int|float,
            currency:str,
            category:str,
            description:str,
            status:str
        ) -> None:
    """
    Function to insert new expense request in database
    """
    cursor = connection.cursor()

    cursor.execute("""INSERT INTO expenses_report 
                   (requested_by,subject,merchant,requested_date,requested_time,amount,currency,category,description,status) 
                   VALUES (?,?,?,?,?,?,?,?,?,?)""",(user_id,subject,merchant,date,current_time,amount,currency,category,description,status,))
    
@error_manager
def fetch_balance_amount_data(
                            connection,
                            user_id:int,
                            expense_id:int) -> dict:
    """
    Function to fetch balance information of user and the expense amount infromation
    to compare and calculate the results required by the buisness logic of the application.
    """    
    cursor = connection.cursor()                 

    #-Get balance information
    cursor.execute("SELECT starting_balance,current_balance ,balance_currency FROM  financial_user_data WHERE user_id = ?",(user_id,))
    balance_data = cursor.fetchone()

    #-Get expense amount information
    cursor.execute("SELECT amount,currency from expenses_report WHERE expense_id = ?",(expense_id,))
    amount_data = cursor.fetchone()

    #-Structure the data into a dict to return them.
    data = {
        "Starting balance":balance_data[0],
        "Current balance":balance_data[1],
        "Currency of current balance":balance_data[2],
        "Expense amount":amount_data[0],
        "Currency of amount":amount_data[1],
    }

    return data


@error_manager
def update_expense_in_database(
                                connection,
                                new_balance:float,
                                user_id:int,
                                status:str,
                                expense_id:int,
                                status_change_time:str,
                                status_change_date:str,
                                percentage_spendet:float|None
                                ):
    """
    Function to update expenses and financial data based on the expense update.
    So if expense was approved this func updates the expense request record to set it
    as approved and calculates the financial data for user.
    """
    

    cursor = connection.cursor()
    
    if isinstance(new_balance,(int,float)) and user_id:
        cursor.execute("UPDATE  financial_user_data SET current_balance = ? WHERE user_id = ?", (new_balance,user_id,))
   
    if status and expense_id and status_change_time and status_change_date:
        cursor.execute("UPDATE expenses_report SET status = ?,status_change_time = ?,status_change_date = ? WHERE expense_id = ?",(status,status_change_time,status_change_date,expense_id))
    
    if status == 'Approved':
        update_day_to_day_chart_values(user_id,percentage_spendet,cursor)
        update_weekly_expenses_chart_values(user_id,percentage_spendet,cursor)


@error_manager
def fetch_expense_for_approval(connection,user_id:int) -> list:
    """
    Function to fetch expense request data from database.
    The expense has not been reviewd to change it status when this func
    tries to fetch it.
    """
   
    approval_data = [ ]

    cursor = connection.cursor()

   
    #-Gets username
    cursor.execute("SELECT username FROM user_authentication WHERE user_id = ?", (user_id,))
    result = cursor.fetchone()

    username = result[0]

    #-Gets expense information.
    cursor.execute("SELECT category,amount,currency,requested_time,requested_date,description,status,expense_id FROM expenses_report WHERE requested_by = ?", (user_id,))
    data = cursor.fetchall()

    for row in data:
        category = row[0]
        amount = f"{row[1]}{row[2]}"
        requested_time = f"{row[3]}\n   {row[4]}"
        description = row[5]
        status = row[6]
        record_id = row[7]
    
        #-tuple structure = ("Owner","Category","Amount","Date & Time","Description","Status","Id")

        approval_data.append((username,category,amount,requested_time,description,status,record_id))

    return approval_data

@error_manager
def fetch_expense_for_approval_details(connection,expense_id:int,user_id:int) -> list:
    
    values = [ ]
    cursor = connection.cursor()


    #-Gets the expense history of the user selected by the user_id provided by the database table.
    cursor.execute("SELECT subject,amount,currency,category,description,requested_date,requested_time,status FROM expenses_report WHERE expense_id = ?",(expense_id,))
    history = cursor.fetchall()

    #-Gets the username of the respected user by refering with user_id.
    cursor.execute("SELECT username FROM user_authentication WHERE user_id = ?", (user_id,))
    user = cursor.fetchone()

    username = user[0]

    
    for data in history:
        subject = data[0]
        amount = f"{data[1]} {data[2]}"
        category = data[3]
        description = data[4]
        time = f"{data[5]} | {data[6]}"
        status = data[7]
        
    
        #-tuple structure. (owner , subject , amount , category , description , time , status)
        values.append((username,subject,amount,category,description,time,status))

    return values

@error_manager
def fetch_user_expense_history(connection,user_id:int) -> list:
    """
    Function to fetch users expense history.
    """
    
    rows = [ ]
    cursor = connection.cursor()

    cursor.execute("SELECT subject,merchant,description,amount,currency,requested_time,requested_date,status,expense_id FROM expenses_report WHERE requested_by = ?",(user_id,))
    result = cursor.fetchall()

    #-Get role from database.
    cursor.execute("SELECT role FROM  financial_user_data WHERE user_id = ?",(user_id,))
    user_role = cursor.fetchone()

    #-Iterates throught the list to filter data and seperate them by user role
    for row in result:
        subject = row[0]
        merchant = row[1]
        description = row[2]
        amount = f"{row[3]} {row[4]}"
        time = row[5]
        date = row[6]
        status = row[7]
        expense_id = row[8]

    
        if user_role[0] != "Adult" and status in ["Approved \nHidden","Hidden"]:
            continue

        rows.append((subject, merchant, description, amount, time, date, status, expense_id))

    return rows

@error_manager
def fetch_data_for_expense_history_details(connection,expense_id:int,user_id:int) -> list:
    """
    Function to fetch data for expense details. user selects a certain expense and database returns the details of 
    that specific expense.
    """
    
    expense_details_data = [ ]
    cursor = connection.cursor()

    #-Get the expense details data
    cursor.execute("SELECT subject, status_change_time,status_change_date,requested_date,requested_time,status FROM expenses_report WHERE expense_id = ?",(expense_id,))
    result = cursor.fetchall()

    #-Get username
    cursor.execute("SELECT username FROM user_authentication WHERE user_id = ?",(user_id,))
    data = cursor.fetchone()

    username = data[0]

    for row in result:
        subject = row[0]
        status_change_time = f"{row[2]} | {row[1]}"
        requested_time = f"{row[3]} | {row[4]}" 
        status = row[5]

    expense_details_data.append((username,subject,status_change_time,requested_time,status))

    return expense_details_data 

@error_manager
def fetch_recent_expenses(connection,user_id:int) -> list:
    """
    Function to fetch recent expenses data for homepage.
    """
    recent_expenses = [ ]
    cursor = connection.cursor()

    cursor.execute("SELECT subject, category, requested_time,requested_date ,amount,currency,status FROM expenses_report WHERE requested_by = ?", (user_id,))
    result = cursor.fetchall()  
  

    for expense in result:
        subject = expense[0]
        category = expense[1]
        time = expense[2]
        amount = f"{expense[4]} {expense[5]}"
        full_date_time = f"{expense[3]} {time}"
            
        if expense[6] in ["Hidden","Declined" ,"Pending","Approved \nHidden"]:
            continue
        else:
            recent_expenses.append([subject,category, time, amount,full_date_time])
              

    return recent_expenses

@error_manager
def fetch_pending_tasks(connection,user_id:int) -> dict:
    """
    Function to fetch pending activity such as 

        Pending Tasks
        Unreported Expenses
        Declined Expenses
        Hidden Status Expenses
    """
    cursor = connection.cursor()


    cursor.execute("SELECT status FROM expenses_report WHERE expense_id = ?",(user_id,))
    result = cursor.fetchall()

    pending_tasks = 0
    unreported_expenses = 0
    declined_expenses = 0
    hidden_status_expenses = 0

    for stats in result:
        status = stats[0]

        if status == "Pending":
            pending_tasks += 1
        elif status == "Hidden":
            unreported_expenses += 1
        elif status == "Declined":
            declined_expenses += 1
        elif status == "Approved \nHidden":
            hidden_status_expenses += 1
    
    dict_of_data = {
        "Pending":pending_tasks,
        "Hidden":unreported_expenses,
        "Declined":declined_expenses,
        "Approved \nHidden":hidden_status_expenses
    }
    
    return dict_of_data

@error_manager
def fetch_username(connection,user_id:int) -> str|None:
   
    cursor = connection.cursor()

    cursor.execute("SELECT username FROM user_authentication WHERE user_id = ?", (user_id,))
    result = cursor.fetchone()

    if result is None:
        return None

    username = result[0]

    return username

@error_manager
def fetch_day_to_day_chart_data(connection,user_id:int) -> list:
    """
    Function to get day to day chart values from  database
    """
    cursor = connection.cursor()

    #-Connect to local database
    cursor.execute("""SELECT 
                    monday_percent,
                    tuesday_percent,
                    wednesday_percent, 
                    thursday_percent, 
                    friday_percent, 
                    saturday_percent, 
                    sunday_percent FROM  weekly_expense_percentages WHERE user_id = ?""",(user_id,))
    data = cursor.fetchone()

    #-Check data type
    if data is not None: 
        data = list(data)
    
    return data

#@error_manager
def update_day_to_day_chart_values(user_id:int,percentage_spendet:float,cursor:any) -> None:
    """
    Function to update the everyday chart values.
    """
    import datetime
    
    #-calculate the week range
    today = datetime.date.today()
    weekday = today.weekday()  
    next_sunday = today + datetime.timedelta(days=(6 - weekday))

    #cursor = connection.cursor()
    cursor.execute("SELECT week_start_date FROM weekly_expense_percentages WHERE user_id = ?", (user_id,))
    result = cursor.fetchone()


    if result is None:
        cursor.execute("""
            INSERT INTO weekly_expense_percentages (user_id, week_start_date, week_end_date)
                VALUES (?, ?, ?)
                ON CONFLICT(user_id) 
                    DO UPDATE SET
                        week_start_date = excluded.week_start_date,
                        week_end_date = excluded.week_end_date;

        """, (user_id, today, next_sunday))

        check_day_for_updating_chart(user_id,today,next_sunday)
  
    if weekday == 0:
        day_column = "monday_percent"
        check_day_for_updating_chart(user_id,today,next_sunday)
        
    elif weekday == 1:
        day_column = "tuesday_percent"
        check_day_for_updating_chart(user_id,today,next_sunday)

    elif weekday == 2:
        day_column = "wednesday_percent"
        check_day_for_updating_chart(user_id,today,next_sunday)

    elif weekday == 3:
        day_column = "thursday_percent"
        check_day_for_updating_chart(user_id,today,next_sunday)

    elif weekday == 4:
        day_column = "friday_percent"
        check_day_for_updating_chart(user_id,today,next_sunday)

    elif weekday == 5:
        day_column = "saturday_percent"        
        check_day_for_updating_chart(user_id,today,next_sunday)

    elif weekday == 6:
        day_column = "sunday_percent"        
        check_day_for_updating_chart(user_id,today,next_sunday)

    else:
        day_column = None

    

    if day_column:
        cursor.execute(f"SELECT {day_column} FROM weekly_expense_percentages WHERE user_id = ?", (user_id,))
        data = cursor.fetchone()

        if data is None or data[0] == 0:
            percentage_spendet = round(percentage_spendet, 1)
            cursor.execute(f"""UPDATE weekly_expense_percentages 
                            SET {day_column} = ? WHERE user_id = ?""",
                        (percentage_spendet, user_id))
            
        else:
            new_percentage = round(data[0] + percentage_spendet, 1)
            cursor.execute(f"""UPDATE weekly_expense_percentages 
                            SET {day_column} = ? WHERE user_id = ?""",
                        (new_percentage, user_id))


#@error_manager
def update_weekly_expenses_chart_values(user_id:int, percentage_spendet:float,cursor) -> None:
    """
    Function to update weekly expenses chart
    """

    #cursor = connection.cursor()

    cursor.execute("""SELECT 
                       week_start_date, 
                       week_end_date,
                       monday_percent,
                       tuesday_percent,
                       wednesday_percent,
                       thursday_percent,
                       friday_percent,
                       saturday_percent,
                       sunday_percent
                       FROM weekly_expense_percentages
                       WHERE user_id = ?""", (user_id,))
    _data_ = cursor.fetchone()
    if _data_ is None:
        return  

    #-Unpack data
    week_start_Date = _data_[0]
    week_end_Date = _data_[1]
    total_percentage = sum(_data_[2:]) 
    
    #-Declaring the total sum of daily expenses
    if total_percentage is None or total_percentage == 0:
        total_percentage = percentage_spendet 


    cursor.execute("""
        INSERT INTO weekly_stats (user_id, week_start, week_end, total)
        VALUES (?, ?, ?, ?)     
        ON CONFLICT(user_id, week_start)
            DO UPDATE SET
            week_end = excluded.week_end,
            total = excluded.total;

      
    """, (user_id, week_start_Date, week_end_Date, total_percentage))

 
@error_manager
def check_day_for_updating_chart(connection,user_id:int,update_date:str,weekend_date:str) -> None:
    """
    Function to check the charts if there is any update needed.
    """

    cursor = connection.cursor()

    
    cursor.execute("SELECT week_start_date,week_end_date FROM weekly_expense_percentages WHERE user_id = ?",(user_id,))
    week_range = cursor.fetchone()

    
    #-Checking if there is any week range in database.
    if week_range != None: 
        week_range = list(week_range)
        Week_Start_Str = week_range[0]
        Week_End_Str= week_range[1]

        Week_Start_Date = datetime.strptime(Week_Start_Str, "%Y-%m-%d").date()
        Week_End_Date = datetime.strptime(Week_End_Str, "%Y-%m-%d").date()

        #-Compare the expense date with the week range
        if not (Week_Start_Date <= update_date <= Week_End_Date ):
            cursor.execute("""SELECT 
                        week_start_date,
                        week_end_date,
                        monday_percent,
                        tuesday_percent,
                        wednesday_percent,
                        thursday_percent,
                        friday_percent,
                        saturday_percent,
                        sunday_percent FROM weekly_expense_percentages WHERE user_id = ?
                        """,(user_id,))
            results = cursor.fetchall()

            #-Check if database of percentages returns anything
            if results: 
                converted_data = list(results[0])
                
                #-Checks if the values are already converted to default
                if converted_data != [None, None, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]:
                    cursor.execute("""
                        UPDATE weekly_expense_percentages
                        SET 
                            week_start_date = ?,
                            week_end_date = ?,
                            monday_percent = 0.0,
                            tuesday_percent = 0.0,
                            wednesday_percent = 0.0,
                            thursday_percent = 0.0,
                            friday_percent = 0.0,
                            saturday_percent = 0.0,
                            sunday_percent = 0.0
                        WHERE user_id = ?
                    """, (update_date,weekend_date,user_id))
            else:
                print("⚠️ No data found for user.")
    else:
        print("There is no week range in database")

@error_manager
def fetch_data_for_weekly_chart(connection,user_id:int) -> list:
    """
    Function to fetch weekly database values.
    """
    
    data_for_weekly_chart = [ ]  
    cursor = connection.cursor()

    cursor.execute("""
        SELECT week_start, week_end, total
        FROM weekly_stats
        WHERE user_id = ?
    """, (user_id,)) 
    results = cursor.fetchall()

    #-Loop to store each row of data
    for data in results:
        #-Convert each tuple into list so it is mutable
        row = list(data)
        expense_percentage = round(row[2], 2)
        #-Third element of the list 
        row[2] = expense_percentage

        #-Stores each row as lists
        data_for_weekly_chart.append(row)  


    return data_for_weekly_chart


