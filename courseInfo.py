import os
import sys
import mysql.connector
import datetime
from PyQt5.QtCore import Qt, QSize, QTimer, QUrl, QDateTime, QDate,  QCoreApplication, QMetaObject
from PyQt5.QtGui import QIcon, QImage, QMovie, QPixmap, QDesktopServices, QFontMetrics
from PyQt5.QtWidgets import QApplication, QFrame, QWidget
from PyQt5.QtWidgets import QGridLayout, QHBoxLayout, QVBoxLayout, QFormLayout, QScrollArea, QGroupBox
from PyQt5.QtWidgets import QDesktopWidget, QLabel, QLineEdit, QPushButton, QDateTimeEdit
from PyQt5.QtWidgets import QFileDialog 
import smtplib
from email.message import EmailMessage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText



class Ui_Form(object):
    def __init__(self, id, user,pw,db):
            self.id = id
            self.user= user
            self.pw = pw
            self.db = db
            self.sender = 'YOUR_EMAIL'
            self.key = 'YOUR_APP_KEY'
            
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(970, 477)
        self.gridLayout = QGridLayout(Form)
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.gridLayout.setSpacing(0)
        self.gridLayout.setObjectName("gridLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName("verticalLayout")
        self.label = QLabel(Form)
        self.label.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)
        self.label.setObjectName("label")
        self.verticalLayout.addWidget(self.label)
        self.label_2 = QLabel(Form)
        self.label_2.setObjectName("label_2")
        self.verticalLayout.addWidget(self.label_2)
        self.label_3 = QPushButton(Form)
        self.label_3.setObjectName("label_3")
        self.verticalLayout.addWidget(self.label_3)
        self.horizontalLayout.addLayout(self.verticalLayout)
        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName("verticalLayout_4")
        self.widget_6 = QWidget(Form)
        self.widget_6.setObjectName('courseId')

        self.gridLayout_2 = QGridLayout(self.widget_6)
        self.gridLayout_2.setObjectName("gridLayout_2")
        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName("horizontalLayout_5")
        self.label_5 = QLabel(self.widget_6)
        self.label_5.setObjectName("label_5")
        self.horizontalLayout_5.addWidget(self.label_5)
        self.label_4 = QLabel(self.widget_6)
        self.label_4.setObjectName("label_4")
        self.horizontalLayout_5.addWidget(self.label_4)
        self.gridLayout_2.addLayout(self.horizontalLayout_5, 0, 0, 1, 1)
        self.verticalLayout_4.addWidget(self.widget_6)
        self.widget_5 = QWidget(Form)
        self.widget_5.setObjectName('courseName')

        self.gridLayout_3 = QGridLayout(self.widget_5)
        self.gridLayout_3.setObjectName("gridLayout_3")
        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName("horizontalLayout_6")
        self.label_7 = QLabel(self.widget_5)
        self.label_7.setObjectName("label_7")
        self.horizontalLayout_6.addWidget(self.label_7)
        self.label_6 = QLabel(self.widget_5)
        self.label_6.setObjectName("label_6")
        self.horizontalLayout_6.addWidget(self.label_6)
        self.gridLayout_3.addLayout(self.horizontalLayout_6, 0, 0, 1, 1)
        self.verticalLayout_4.addWidget(self.widget_5)
        self.widget_4 = QWidget(Form)
        self.widget_4.setObjectName('instructor')

        self.gridLayout_4 = QGridLayout(self.widget_4)
        self.gridLayout_4.setObjectName("gridLayout_4")
        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName("horizontalLayout_7")
        self.label_9 = QLabel(self.widget_4)
        self.label_9.setObjectName("label_9")
        self.horizontalLayout_7.addWidget(self.label_9)
        self.label_8 = QLabel(self.widget_4)
        self.label_8.setObjectName("label_8")
        self.horizontalLayout_7.addWidget(self.label_8)
        self.gridLayout_4.addLayout(self.horizontalLayout_7, 0, 0, 1, 1)
        self.verticalLayout_4.addWidget(self.widget_4)
        self.widget_3 = QWidget(Form)
        self.widget_3.setObjectName('classroom')


        self.gridLayout_5 = QGridLayout(self.widget_3)
        self.gridLayout_5.setObjectName("gridLayout_5")
        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName("horizontalLayout_8")
        self.label_11 = QLabel(self.widget_3)
        self.label_11.setObjectName("label_11")
        self.horizontalLayout_8.addWidget(self.label_11)
        self.label_10 = QLabel(self.widget_3)
        self.label_10.setObjectName("label_10")
        self.horizontalLayout_8.addWidget(self.label_10)
        self.gridLayout_5.addLayout(self.horizontalLayout_8, 0, 0, 1, 1)
        self.verticalLayout_4.addWidget(self.widget_3)
        self.widget_2 = QWidget(Form)
        self.widget_2.setObjectName('msg')


        self.gridLayout_6 = QGridLayout(self.widget_2)
        self.gridLayout_6.setObjectName("gridLayout_6")
        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName("horizontalLayout_9")
        self.label_13 = QLabel(self.widget_2)
        self.label_13.setObjectName("label_13")
        self.horizontalLayout_9.addWidget(self.label_13)
        self.label_12 = QLabel(self.widget_2)
        self.label_12.setObjectName("label_12")
        self.horizontalLayout_9.addWidget(self.label_12)
        self.gridLayout_6.addLayout(self.horizontalLayout_9, 0, 0, 1, 1)
        self.verticalLayout_4.addWidget(self.widget_2)
        self.widget_7 = QWidget(Form)
        self.gridLayout_8 = QGridLayout(self.widget_7)
        self.gridLayout_8.setObjectName("gridLayout_8")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.label_16 = QLabel(self.widget_7)
        self.label_16.setObjectName("label_16")
        self.horizontalLayout_2.addWidget(self.label_16)
        self.label_17 = QLabel(self.widget_7)
        self.label_17.setObjectName("label_17")
        self.horizontalLayout_2.addWidget(self.label_17)
        self.gridLayout_8.addLayout(self.horizontalLayout_2, 0, 0, 1, 1)
        self.verticalLayout_4.addWidget(self.widget_7)
        self.widget = QWidget(Form)
        self.widget.setObjectName('zoom')
        self.widget_7.setObjectName('material')
        self.gridLayout_7 = QGridLayout(self.widget)
        self.gridLayout_7.setObjectName("gridLayout_7")
        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName("horizontalLayout_10")
        self.label_15 = QLabel(self.widget)
        self.label_15.setObjectName("label_15")
        self.horizontalLayout_10.addWidget(self.label_15)
        self.label_14 = QLabel(self.widget)
        self.label_14.setObjectName("label_14")
        self.horizontalLayout_10.addWidget(self.label_14)
        self.gridLayout_7.addLayout(self.horizontalLayout_10, 0, 0, 1, 1)
        self.verticalLayout_4.addWidget(self.widget)
        self.horizontalLayout.addLayout(self.verticalLayout_4)
        self.gridLayout.addLayout(self.horizontalLayout, 0, 0, 1, 1)
        self.label.setBuddy(self.label)

        QMetaObject.connectSlotsByName(Form)
        
        id_icon = QPixmap('identification_icon.png').scaledToWidth(40)
        self.label_5.setPixmap(id_icon)
        course_icon = QPixmap('course_icon.png').scaledToWidth(40)
        self.label_7.setPixmap(course_icon)
        
       
        instructor_icon = QPixmap('doctor_icon.png').scaledToWidth(40)
        self.label_9.setPixmap(instructor_icon)
       
        classroom_icon = QPixmap('chalkboard_icon.png').scaledToWidth(40)
        self.label_11.setPixmap(classroom_icon)
        
        msg_icon = QPixmap('message_icon.png').scaledToWidth(40)
        self.label_13.setPixmap(msg_icon)
      
        zoom_icon = QPixmap('zoom_icon.png').scaledToWidth(40)
        self.label_15.setPixmap(zoom_icon)
     
        material_icon = QPixmap('books_icon.png').scaledToWidth(40)
        self.label_16.setPixmap(material_icon)
             
    def sendEmail(self):
            subject = 'Upcoming Lecture'
            msg = MIMEMultipart('alternative')
            body= f'''
            <h2>{self.label_4.text()}</h2>
            <h2>{self.label_6.text()}</h2>
            <h3>{self.label.text()}</h3>
            <h3>{self.label_2.text()}</h3>
            {self.label_8.text()}
            {self.label_10.text()}
            {self.label_12.text()}
            {self.label_14.text()}
            {self.label_17.text()}
            '''
            msg['subject'] = subject
            msg['From'] = self.sender
            msg['To'] = self.receiver
            msg.attach(MIMEText(body, 'html'))
            #msg.set_content(body)
            #s= smtplib.SMTP('localhost')
            #s.login(self.sender,self.key)
            #s.send_message(msg)
            gmailsmpt = smtplib.SMTP('smtp.gmail.com', port= "587")
            gmailsmpt.ehlo()
            gmailsmpt.starttls()
            gmailsmpt.login(self.sender, self.key)
            gmailsmpt.send_message(msg)
            gmailsmpt.quit()
            
            

            self.label_3.setText("Email has been sent!😉")
            self.label_3.setEnabled(False)
            
    def loadcourseInfo(self,courseId):
            conn = mysql.connector.connect(user=self.user,password=self.pw,database=self.db)
            cursor = conn.cursor(buffered=True)
            
            cursor.execute('select c.*, group_concat(distinct material_link separator ", ")from course c inner join coursematerials cm on c.course_id = cm.course_id where c.course_id = %s group by course_id;', [courseId])
            conn.commit()
            values = cursor.fetchall()
            cursor.execute('select email_address from student where student_id = 1;')
            self.receiver = cursor.fetchall()[0][0]
                
            courseInfo = values[0]
            timedelta =  datetime.datetime.combine(datetime.datetime(2022,2,2), datetime.datetime.now().time()) - datetime.datetime(2022,2,2)
            diff = (courseInfo[5]) - timedelta
            self.label_4.setText("Course ID: "+courseInfo[0])
            self.label_6.setText("Course Name: "+ courseInfo[1])
            self.label_8.setText("Instructor: "+courseInfo[2])
            self.label_10.setText("Classroom: "+courseInfo[3])
            self.label_12.setText("Teacher\'s message: "+ courseInfo[4])
            self.label_2.setText("Course Time: "+ str(courseInfo[5]))
            self.label.setText("Course Date: "+ str(courseInfo[6]))
            zoomUrl = "<a href="+courseInfo[7]+">Zoom Link</a>"
            self.label_14.setText(zoomUrl)
            if ', ' in courseInfo[8]: #more than one materials
                        links = courseInfo[8].split(',')
                        count = 0 
                        res=''
                        for link in links:
                                material_url = "<a href="+link+">Link_"+str(count)+"</a>"
                                count+=1
                                res+=material_url+" "
                        self.label_17.setText("Course materials: "+res) 
            else:
                self.label_17.setText("Course materials: "+courseInfo[8])
                                
                        
            self.label_3.setText("Send Email")
            self.label_3.clicked.connect(self.sendEmail)
            self.label_12.setWordWrap(True)
            self.label_14.setWordWrap(True)
            self.label_17.setOpenExternalLinks(True)
            self.label_14.setOpenExternalLinks(True)
            self.label_17.setWordWrap(True)

style = '''
#Form{
        background-color: #CDF0EA;
}
#zoom, #material, #msg, #classroom, #instructor, #courseId, #courseName{
        background-color:white;
        border-radius:22px solid black;
        margin: 5px;
}
QLabel{
        font-family: Arial, Helvetica, sans-serif;
        font-size: 15px;
}
#label{
        background-color:#F6C6EA;
        margin:5px;
        border-radius: 25px;
        border: 3px solid white;
        padding: 15px;
        font-size: 20px;
        font-weight: 500;
}
#label_2{
        background-color:#FAF4B7;
        margin:5px;
        border-radius: 25px;
        border: 3px solid white;
        padding: 15px;
        font-size: 20px;
        font-weight: 500;
}
#label_3{
        background-color:#F9F9F9;
        margin:5px;
        border-radius: 25px;
        padding: 15px;
        font-size: 20px;
        font-weight: 500;
        border: 4px double white;
}
#label_3:hover{
    background-color: #ecf5ff;
    color: #409eff;
}
#label_3:pressed, #label_3:clicked{
    border: 5px double #3a8ee6;
    color: #409eff;
}

#label_5, #label_7, #label_9, #label_11, #label_13, #label_16, #label_15{
        margin-left: 150px;
}





'''



if __name__ == "__main__":
    import sys
    app = QApplication(sys.argv)
    dbuserinput = sys.argv[1] # database username
    dbpasswordinput = sys.argv[2] # database password
    dbdatabaseinput = sys.argv[3] # database name
    Form = QWidget()
    ui = Ui_Form(1,dbuserinput,dbpasswordinput,dbdatabaseinput)
    ui.setupUi(Form)
    Form.show()
    ui.loadcourseInfo("comp3278")
    Form.setStyleSheet(style)
    sys.exit(app.exec_())
