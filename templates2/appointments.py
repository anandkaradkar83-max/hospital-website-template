from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# MySQL Configuration
db = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="Tan@1234",
    database="appointments"
)

cursor = db.cursor()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/book_appointment', methods=['POST'])
def book_appointment():
    patient_name = request.form['patient_name']
    appointment_time = request.form['appointment_time']
    patient_number = request.form['patient_number']
    doctor_name = request.form['doctor_name']
    
    try:
        cursor.execute("INSERT INTO appointments (patient_name, appointment_time, patient_number, doctor_name) VALUES (%s, %s, %s, %s)", (patient_name, appointment_time, patient_number, doctor_name))
        db.commit()
        return "Appointment booked successfully!"                       
    except mysql.connector.Error as err:
        return "Error: Appointment slot already booked. Please select another time slot."

if __name__ == '__main__':
    app.run(debug=True)
