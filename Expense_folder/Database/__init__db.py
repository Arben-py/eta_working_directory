    #-Module to create the database file and schema
    #-Developed by:Arben Bajrami 

import sqlite3 
import sys
import os
from functools import wraps
import logging


"""
Database constructor file with error manager function.

the decoratior will be imported to the other scripts as well
for testing and performance reasons

"""
# Configure the logger
logging.basicConfig(
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - [%(funcName)s] - %(message)s",
    filename="database_errors.log",
    filemode="a"
)
# Also add it to the console.
console = logging.StreamHandler()
console.setLevel(logging.ERROR)
formatter = logging.Formatter("%(asctime)s - %(levelname)s - [%(funcName)s] - %(message)s")
console.setFormatter(formatter)
logging.getLogger().addHandler(console)


def connect_database():
    """
    Function to establish a connection with the database.
    """
    if getattr(sys, "frozen", False):
        base = os.path.dirname(os.path.dirname(sys.executable))
    else:
        base = os.path.dirname(os.path.abspath(__file__))
        

    db_path = os.path.join(base, "Expense_Tracker.db")

    return sqlite3.connect(db_path)


def error_manager(func):
    """
    Decorator to handle database errors safely and log them
    """
    @wraps(func)
    def wrapper(*args, **kwargs):

        # Connect to local database
        connection = connect_database()

        try:
            # Tries to excecute the query.
            # If succesfull it commits the changes
            result = func(connection, *args, **kwargs)
            connection.commit()
            return result

        except sqlite3.IntegrityError as error:
            # If there is an error the decorator rolls back the database
            # and loggs the error to database errors log
            logging.error(f"Integrity Error: {error}")
            connection.rollback()
            raise

        except sqlite3.OperationalError as error:
            logging.error(f"Operational Error: {error}")
            connection.rollback()
            raise

        except sqlite3.ProgrammingError as error:
            logging.error(f"Programming Error: {error}")
            connection.rollback()
            raise
        
        except sqlite3.DatabaseError as error:
            logging.error(f"Database Error: {error}")
            connection.rollback()
            raise

        except sqlite3.Error as error:
            logging.error(f"General SQLite Error: {error}")
            connection.rollback()
            raise

        except  Exception as exception:
            logging.error(f"Unhandled exception in {func.__name__} : {exception}")
            connection.rollback()
            raise

        finally:
            connection.close()

    return wrapper


def create_database():
    """
    Function to create database schema
    """
    conn = connect_database()  
    cursor = conn.cursor()

    cursor.executescript("""
    CREATE TABLE IF NOT EXISTS user_authentication (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        created_at_time TEXT NOT NULL,
        created_at_date TEXT NOT NULL,
        last_logget_in_time TEXT DEFAULT NULL,
        last_logget_in_date TEXT DEFAULT NULL
    );

    CREATE TABLE IF NOT EXISTS financial_user_data (
        user_id INTEGER PRIMARY KEY,
        role TEXT CHECK(role IN ('Adult', 'Child')) NOT NULL,
        adult_account_id INTEGER,
        birthday TEXT,
        starting_balance REAL NOT NULL DEFAULT 0 CHECK(starting_balance >= 0),
        current_balance REAL NOT NULL DEFAULT 0 CHECK(current_balance >= 0),
        balance_currency TEXT,
        income REAL DEFAULT 0 CHECK(income >= 0),
        income_currency TEXT,
        FOREIGN KEY (user_id)
            REFERENCES user_authentication(user_id)
            ON DELETE CASCADE
    );

    CREATE TABLE IF NOT EXISTS expenses_report (
        expense_id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject TEXT NOT NULL,
        merchant TEXT NOT NULL,
        requested_date TEXT NOT NULL,
        requested_time TEXT NOT NULL,
        amount REAL NOT NULL CHECK(amount > 0),
        currency TEXT NOT NULL,
        category TEXT NOT NULL,
        description TEXT NOT NULL,
        status TEXT CHECK(status IN (
            'Approved', 'Pending', 'Declined', 'Hidden', 'Approved \nHidden'
        )) NOT NULL DEFAULT 'Pending',
        status_change_time TEXT DEFAULT NULL,
        status_change_date TEXT DEFAULT NULL,
        reviewed_by INTEGER,
        requested_by INTEGER,
                         
        FOREIGN KEY (reviewed_by)
            REFERENCES user_authentication(user_id)
                         
        FOREIGN KEY (requested_by) REFERENCES user_authentication(user_id)
            ON DELETE CASCADE
    );

    CREATE TABLE IF NOT EXISTS weekly_expense_percentages (
        daily_chart_id INTEGER PRIMARY KEY AUTOINCREMENT,
        week_start_date TEXT NOT NULL,
        week_end_date TEXT NOT NULL,
        monday_percent REAL DEFAULT 0,
        tuesday_percent REAL DEFAULT 0,
        wednesday_percent REAL DEFAULT 0,
        thursday_percent REAL DEFAULT 0,
        friday_percent REAL DEFAULT 0,
        saturday_percent REAL DEFAULT 0,
        sunday_percent REAL DEFAULT 0,
        user_id INTEGER NOT NULL UNIQUE,
        FOREIGN KEY (user_id)
            REFERENCES user_authentication(user_id)
            ON DELETE CASCADE
    );

    CREATE TABLE IF NOT EXISTS weekly_stats (
        weekly_stats_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL ,
        week_start TEXT NOT NULL,
        week_end TEXT NOT NULL,
        total REAL NOT NULL DEFAULT 0,
        UNIQUE(user_id, week_start),
        FOREIGN KEY (user_id)
            REFERENCES user_authentication(user_id)
            ON DELETE CASCADE
    );
                         
    CREATE TABLE IF NOT EXISTS sessions (
        token_hash TEXT PRIMARY KEY,
        user_id INTEGER NOT NULL,
        expires_at TEXT NOT NULL
    );
""")
    conn.commit()
    conn.close()
    
    _init_db()

def _init_db():
    """
    Function to define journal mode and enable foreign keys
    """
    conn = connect_database()
    cursor = conn.cursor()

    cursor.execute("""
                   PRAGMA journal_mode=WAL
                   """)  
    
    cursor.execute("""
                    PRAGMA foreign_keys = ON;
                    """)

    conn.close()
    
@error_manager
def check_unique_constraints(connection, table_name):

    indexes = connection.execute(
        f"PRAGMA index_list({table_name})"
    ).fetchall()

    for index in indexes:

        index_name = index[1]
        is_unique = index[2]

        if is_unique:
            columns = connection.execute(
                f"PRAGMA index_info('{index_name}')"
            ).fetchall()

            unique_columns = [column[2] for column in columns]

            print("UNIQUE constraint:", unique_columns)

#check_unique_constraints("weekly_stats")

create_database()