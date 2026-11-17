import mysql.connector

class studentDAO:
    def __init__(self):
        self.con = mysql.connector.connect(
            host = "localhost",
            user = "root"
            password = ""
            database = "stud_db"
        )

        self.cur = self.con.cursor()


    # insert student 
    def insert_student(self,student):

        query = """
        INSERT INTO students
        (roll_no,name,age,course,email,phone)
        VALUES (%s,%s,%s,%s,%s,%s)
        """

        values = (
            student.get_roll_no(),
            student.get_name(),
            student.get_age(),
            student.get_course(),
            student.get_email(),
            student.get_phone()
        )

        self.cur.execute(query,values)
        self.con.commit()

        print("student inserted successfully")


    # display all students 
    def get_all_students(self):

        query = "SELECT * INTO students"

        self.cur.execute(query)

        records = self.cur.fetchall()

        for row in records:
         print(row)


    

