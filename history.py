import os
import sys
import cv2
import mysql.connector


from PyQt5.QtCore import Qt, QSize, QTimer, QUrl, QDateTime, QDate
from PyQt5.QtGui import QIcon, QImage, QMovie, QPixmap, QDesktopServices
from PyQt5.QtWidgets import QApplication, QFrame, QWidget
from PyQt5.QtWidgets import QGridLayout, QHBoxLayout, QVBoxLayout, QFormLayout, QScrollArea, QGroupBox
from PyQt5.QtWidgets import QDesktopWidget, QLabel, QLineEdit, QPushButton, QDateTimeEdit
from PyQt5.QtWidgets import QFileDialog 

class HistoryGUI(QWidget):
     # ~~~~~~~~ constructor ~~~~~~~~
    def __init__(self):
        super().__init__()
        self.init_UI()
        
        return
    def init_UI(self):
        
        self.setWindowTitle("History")
        layout = QVBoxLayout()
        
        userhistroy = QHBoxLayout()
        timelayout = QHBoxLayout()
        title = QHBoxLayout()
        
        
        self.scroll = QScrollArea()
        self.scroll.setFrameShape(QFrame.NoFrame)
        
        self.usrhis = QLabel('Activity History')
        self.usrhis.setObjectName("userhistory")
        self.usrhis.setAlignment(Qt.AlignLeft)
                
        # From label 
        self._from = QLabel('From')
        self._from.setAlignment(Qt.AlignCenter)
        self._from.setObjectName("from")
        
        # To label
        self.to = QLabel('To')
        self.to.setAlignment(Qt.AlignCenter)
        self.to.setObjectName("to")

        
        # start date 
        self.sdate = QDateTimeEdit(QDateTime.currentDateTime().addSecs(-3600*24*15))
        self.sdate.setDisplayFormat("yyyy-MM-dd hh:mm:ss")
        self.sdate.dateTimeChanged.connect(lambda: self.loadhistroy())
        self.sdate.setCalendarPopup(True)
        # end date 
        self.edate = QDateTimeEdit(QDateTime.currentDateTime())
        self.edate.setDisplayFormat("yyyy-MM-dd hh:mm:ss")
        self.edate.dateTimeChanged.connect(lambda: self.loadhistroy())
        self.edate.setCalendarPopup(True)
        
        #set title label 
        self.name = QLabel("Name")
        self.name.setObjectName('name')
        self.name.setAlignment(Qt.AlignCenter)
        self.loginDate = QLabel("Login Date")
        self.loginDate.setObjectName('loginDate')
        self.loginDate.setAlignment(Qt.AlignCenter)
        self.loginTime = QLabel('Login Time')
        self.loginTime.setObjectName('loginTime')
        self.loginTime.setAlignment(Qt.AlignCenter)
        self.logOutTime = QLabel("LogOut Time")
        self.logOutTime.setObjectName('logoutTime')
        self.logOutTime.setAlignment(Qt.AlignCenter)
        self.duration = QLabel('Duration')
        self.duration.setObjectName('duration')
        self.duration.setAlignment(Qt.AlignCenter)
        
        
        # self.dataform.addRow()
        # self.loadhistroy()
        
        # scroll.setLayout(self.list)

        userhistroy.addWidget(self.usrhis)
        
        timelayout.addWidget(self._from)
        timelayout.addWidget(self.sdate)
        timelayout.addWidget(self.to)
        timelayout.addWidget(self.edate)
        
        title.addWidget(self.name)
        title.addWidget(self.loginDate)
        title.addWidget(self.loginTime)
        title.addWidget(self.logOutTime)
        title.addWidget(self.duration)
        
        layout.addLayout(userhistroy)
        layout.addLayout(timelayout)
        layout.addLayout(title)
        layout.addWidget(self.scroll)
        
        self.setLayout(layout)
        return
   
    
    def loadhistroy(self):
        conn = mysql.connector.connect(user="root",password="root",database="project")
        cursor = conn.cursor(buffered=True)
        startDateTime = self.sdate.dateTime().toString(self.sdate.displayFormat())
        endDateTime = self.edate.dateTime().toString(self.edate.displayFormat())
        
        cursor.execute('select name, l.login_date, l.login_time, l.logout_time from student s inner join loginhistory l on s.student_id = l.student_id where TIMESTAMPDIFF(SECOND, CONCAT(l.login_date," ",l.login_time), %s) <= 0 and TIMESTAMPDIFF(SECOND, CONCAT(l.login_date," ",l.logout_time), %s) >= 0;', [startDateTime,endDateTime])
        conn.commit()
        values = cursor.fetchall()
        # print(values)
        list = QVBoxLayout()
        self.widget = QWidget()
        self.widget.setObjectName("test")
        for element in values:
            row = QHBoxLayout()
        
            diff = element[3]-element[2]
            data = QLabel(element[0]+"       "+element[1].strftime('%Y-%m-%d')+"       "+str(element[2])+"       "+str(element[3])+"       "+str(diff))
            data.setAlignment(Qt.AlignCenter)
            data.setObjectName("data")
            
            row.addWidget(data)
            
        
            
            list.addLayout(row)
        
        self.widget.setLayout(list)
        self.scroll.setWidgetResizable(True)
        self.scroll.setWidget(self.widget)
        
        
        
stylesheet='''
   QWidget{
       background-color:#f3f3f3;
       margin: 0px;
       padding: 0px;
    }
    QLabel#userhistory{
        background-color:#fff;
        font-size: 28px;
        font-family: ubuntu, arial;
        padding: 5px;
        color: #4484e5;
        border: 600;
    }
    #from, #to{
        font-size:18px;
        font-family: ubuntu, arial;
    }
    QDateTimeEdit{
        background-color: #fff;
        border: 2px solid black;
        border-radius: 4px;
        margin: 5px;
    }
    #name,#loginDate, #loginTime, #logoutTime, #duration{
        color: #98A5AB;
        font-family:ubuntu, arial;
        border: 400;
    }
    #data{
        background-color: white;
        border-radius: 4px;
        font-family:ubuntu, arial;
        border: 200;
    }
    #data:hover{
        background-color: #f8f9fb;
        border: solid black;
        border-radius: 3px;
    }
    

'''
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    gui = HistoryGUI()
    gui.setStyleSheet(stylesheet)
    gui.loadhistroy()
    gui.resize(920,477)
    gui.show()
    
    sys.exit(app.exec_())