from flask import Flask ,render_template ,request ,jsonify
import bcrypt
import sqlite3 


app = Flask(__name__)
DATABASE = "App_Database.db"

def get_database():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def hash_password(new_password):
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(new_password.encode("utf-8"),salt)
    return hashed_password


@app.route("/reset_password")
def main():
    return render_template("reset_password.html")

usernames = []

@app.route("/api/reset_password", methods=["POST"])
def home():
    data_backend = request.get_json()
    
    new_password = data_backend.get("new_password")
    username = data_backend.get("username")
    if username:
        usernames.append(username)
        print(f"Username = {username}")
    
    if not new_password:
        return jsonify({"message": "New Password is required!"}), 400
    
    if len(new_password) < 6:
        return jsonify({"message":"Password must be at least 6 characters long!"}) 

    if new_password:
        username = usernames[0]

        hashed_pass = hash_password(new_password)
        print(f"Username: {username}, New Password: {new_password}")
        print(f"Hashed Password: {hashed_pass}")
        
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute("UPDATE user_authentication SET password = ? WHERE username = ?",(hashed_pass,username))
        conn.commit()
        conn.close()
       

        print(usernames)
        usernames.clear()
        print(usernames)
        return jsonify({"message":f"Password for {username} has been successfully updated!"})
    
if __name__ == "__main__":
    app.run(debug=True)
    
