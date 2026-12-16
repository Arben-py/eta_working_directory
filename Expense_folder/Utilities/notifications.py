    #-Module to handle winotify notifications sended to users device.
    #-Developed by:Arben Bajrami



from winotify import Notification ,audio
from Utilities.constants import *
from Utilities.icons import notifications


class Send_Notification:
    """
    Manager class for notifications of the Expense Tracker App.
    """

    def __init__(self,message_code:int) -> None:

        self.icon = notifications["Main icon"]
        self.message_code = message_code 
        self.check_ms()


    def check_ms(self):
        """
        Function to check the message code in order to notify user 
        with the right notification 
        """
        if self.message_code == LOGIN_SUCCESS:
            self.login_winotify()
        
        elif self.message_code == SIGN_UP_SUCCESS:
            self.signup_winotify()

        elif self.message_code == EMAIL_DELIVERED:
            self.email_deliverd_winotify()
        
        elif self.message_code == EMAIL_FAILED:
            self.email_failed_winotify()

        elif self.message_code == EXPENSE_REQUESTED_SUCCESFULLY:
            self.expense_request_winotify()
        
        elif self.message_code == HIDDEN_EXPENSE_REQUESTED_SUCCESFULLY:
           self.hidden_expense_request_winotify()
        
        elif self.message_code == EXPENSE_APPROVED_SUCCESSFULLY:
            self.expense_approved_succesfully_winotify()

        elif self.message_code == EXPENSE_DECLINED_SUCCESSFULLY:
            self.expense_declined_successfully_winotify

    

    def login_winotify(self):
        """
        Sends notification when user logges in succesfully.
        """
        toast = Notification(app_id="Expense Tracker App",
                                title="User Log in",
                                msg="Login Successful!",
                                icon=self.icon,
                                duration="short")
        toast.set_audio(audio.SMS, loop=False)
        toast.show()
    
    def signup_winotify(self):
        """
        Sends notification when user signs in succesfully        
        """
        toast = Notification(app_id="Expense Tracker App",
                               title="User Sign up",
                               msg="Sign Up completed successfully!",
                               icon=self.icon,
                               duration="short")
        toast.set_audio(audio.SMS, loop=False)
        toast.show()

    def email_deliverd_winotify(self):
        """
        Sends notification when recovery email was sent successfully.
        """
        print("User signet in succesfully!")

        toast = Notification(app_id="Expense Tracker App",
                                title="Account Recovery",
                                msg="An email has been sent to your email account!",
                                icon=self.icon,
                                duration="short",)
        toast.set_audio(audio.SMS, loop=False)
        toast.show()

    def email_failed_winotify(self):
        """
        Sends notification when recovery email failes to send.
        """
        toast = Notification(app_id="Expense Tracker App",
                                title="Error",
                                msg=f"Failed to send recovery email.",
                                icon=self.icon,
                                duration="Long")
        toast.set_audio(audio.Mail, loop=False)
        toast.show()

    def expense_request_winotify(self):
        """
        Sends notification when user expense request is succesfull
        """
        toast = Notification(app_id="Expense Tracker App",
                                title="Expense Requesting",
                                msg="Expense Requested Successfully!",
                                icon=self.icon,
                                duration="short")
        toast.set_audio(audio.SMS, loop=False)
        toast.show()

    def hidden_expense_request_winotify(self):
        """
        Sends notification when user hidden expense request is succesfull
        """

        toast = Notification(app_id="Expense Tracker App",
                                title="Expense Requesting",
                                msg="Expense Requested Successfully!\nThis Expense Is Hidden.",
                                icon=self.icon,
                                duration="short")
        toast.set_audio(audio.SMS, loop=False)
        toast.show()

    
    def expense_approved_succesfully_winotify(self):
        """
        Sends notification when user expense approves succesfully.
        """

        toast = Notification(app_id="Expense Tracker App",
                                title="Expense Approval",
                                msg="Expense Approved Successfully!",
                                icon=self.icon,
                                duration="short")
        toast.set_audio(audio.SMS, loop=False)
        toast.show()

    
    def expense_declined_successfully_winotify(self):
        """
        Sends notification when user expense declined succesfully.
        """

        toast = Notification(app_id="Expense Tracker App",
                                title="Expense Approval",
                                msg="Expense Declined Successfully!",
                                icon=self.icon,
                                duration="short")
        toast.set_audio(audio.SMS, loop=False)
        toast.show()