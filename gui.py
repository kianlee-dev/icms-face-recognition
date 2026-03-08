import sys
import time


import mysql.connector
from PyQt5.QtWidgets import QApplication, QWidget, QListWidgetItem, QLabel, QHBoxLayout, QVBoxLayout, QScrollArea, QStackedWidget
from PyQt5.uic import loadUi
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import QThread, pyqtSignal, Qt
from courseInfo import Ui_Form
import login_history
from datetime import datetime, date, timedelta, time as dtime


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

class customListWidgetItem(QListWidgetItem):
    def __init__(self, text1, text2, course_id):
        super().__init__()
        self.course_id = course_id
        self.widget = QWidget()

        self.nameLabel1 = QLabel()
        self.nameLabel1.setText(text1)
        self.nameLabel1.setStyleSheet("font-weight: bold; font-size: 13px;")
        self.nameLabel2 = QLabel()
        self.nameLabel2.setText(text2)
        self.nameLabel3 = QLabel()
        self.nameLabel3.setText(str(course_id))
        self.nameLabel3.setStyleSheet("font-weight: bold; font-size: 15px;")


        self.avatarLabel = QLabel()
        self.avatarLabel.setPixmap(QPixmap("arrow.png").scaled(10, 10))

        self.vbox = QVBoxLayout()
        self.vbox.addWidget(self.nameLabel3)
        self.vbox.addWidget(self.nameLabel1)
        self.vbox.addWidget(self.nameLabel2)

        self.hbox = QHBoxLayout()
        self.hbox.addLayout(self.vbox)
        self.hbox.addStretch(1)
        self.hbox.addWidget(self.avatarLabel)
        

        self.widget.setLayout(self.hbox)

        self.setSizeHint(self.widget.sizeHint())


class reminderThread(QThread):
    signal = pyqtSignal(dict)

    def __init__(self, loginUserId, dbuserinput, dbpasswordinput, dbdatabaseinput):
        self.loginUserId = loginUserId
        self.dbuserinput = dbuserinput
        self.dbpasswordinput = dbpasswordinput
        self.dbdatabaseinput = dbdatabaseinput
        self.dbinfos = [self.dbuserinput, self.dbpasswordinput, self.dbdatabaseinput]
        super().__init__()
    
    def run(self):
        today = date.today().strftime("%Y-%m-%d")
        conn = mysql.connector.connect(user=self.dbuserinput, password=self.dbpasswordinput, database=self.dbdatabaseinput)
        cursor = conn.cursor()
        cursor.execute('SELECT course.course_id, course.course_time ' +
                        'FROM enroll LEFT JOIN student ON enroll.student_id = student.student_id ' +
                        'LEFT JOIN course ON enroll.course_id = course.course_id ' +
                        'WHERE student.student_id = %s And course.course_date = %s', [self.loginUserId, today])
        results = cursor.fetchall()
        conn.close()
        cursor.close()
        todayStartTime = datetime.combine(date.today(), dtime.min)
        while True:
            for result in results:
                if todayStartTime + result[1] - datetime.now() < timedelta(seconds= -1):
                    self.signal.emit({'course_id': result[0], 'remain_time': "0"})
                    continue
                if todayStartTime + result[1] - datetime.now() < timedelta(minutes= 5):
                    self.signal.emit({'course_id': result[0], 'remain_time': "5 minutes"})
                    continue
                if todayStartTime + result[1] - datetime.now() < timedelta(minutes= 15):
                    self.signal.emit({'course_id': result[0], 'remain_time': "15 minutes"})
                    continue
                if todayStartTime + result[1] - datetime.now() < timedelta(minutes = 30):
                    self.signal.emit({'course_id': result[0], 'remain_time': "30 minutes"})
                    continue
                if todayStartTime + result[1] - datetime.now() < timedelta(hours = 1):
                    self.signal.emit({'course_id': result[0], 'remain_time': "1 hour"})
            time.sleep(60)
        

class CourseTimetableWindow(QWidget):
    def __init__(self, loginUserId, dbuserinput, dbpasswordinput, dbdatabaseinput):
        super(CourseTimetableWindow, self).__init__()
        self.loginUserId = loginUserId
        self.dbinfos = [dbuserinput, dbpasswordinput, dbdatabaseinput]
        self.thread1 = reminderThread(loginUserId, dbuserinput, dbpasswordinput, dbdatabaseinput)
        self.thread1.start()
        self.thread1.signal.connect(lambda item: self.showReminder(item))
        self.reminderList = []
        loadUi('3278timetable.ui', self)
        self.calendarWidget.selectionChanged.connect(self.calendarDateChanged)
        self.coursesListWidget.itemClicked.connect(lambda item: self.showCourseDetail(item.course_id))
        self.loginHistoryButton.clicked.connect(self.showLoginHistory)
        self.showCoursesByDate(loginUserId, self.calendarWidget.selectedDate().toString('yyyy-MM-dd'), dbuserinput, dbpasswordinput, dbdatabaseinput)
        self.reminderLabel = QLabel()
        self.reminderLabel.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        self.reminderLabel.setWordWrap(True)
        self.reminderLabel.setStyleSheet("font-weight: bold; font-size: 15px; color: green;")

    def showReminder(self, item):
        if item['remain_time'] == '0':
            self.reminderList = [i for i in self.reminderList if i['course_id'] != item['course_id']]
        else:
            appendFlag = True
            for i in self.reminderList:
                if i['course_id'] == item['course_id']:
                    i['remain_time'] = item['remain_time']
                    appendFlag = False
                    break
            if appendFlag:
                self.reminderList.append(item)
            self.showCourseDetail(item['course_id'])
        reminderText = ""
        for i in self.reminderList:
            reminderText += "Class " + i['course_id'] + " will start in about " + i['remain_time'] + '\n'
        self.reminderLabel.setText(reminderText)
        self.reminderListScroll.setWidget(self.reminderLabel)
    
    def showCourseDetail(self, course_id):
        self.detailWindow = QWidget()
        self.courseDetailui = Ui_Form(course_id,self.dbinfos[0],self.dbinfos[1],self.dbinfos[2])
        self.courseDetailui.setupUi(self.detailWindow)
        self.detailWindow.setStyleSheet(style)
        self.detailWindow.show()
        self.courseDetailui.loadcourseInfo(course_id)

    def showLoginHistory(self):
        self.loginHistorywindow = login_history.LoginHistoryWindow(self.loginUserId,self.dbinfos[0],self.dbinfos[1],self.dbinfos[2])  # 1 is for demo, please change it to the real login user id
        self.loginHistorywindow.show()
        

    def calendarDateChanged(self):
        dateSelected = self.calendarWidget.selectedDate().toString('yyyy-MM-dd')
        self.coursesListWidget.clear()
        self.showCoursesByDate(self.loginUserId, dateSelected, self.dbinfos[0], self.dbinfos[1], self.dbinfos[2])

    def showCoursesByDate(self, loginUserId, dateSelected, dbuserinput, dbpasswordinput, dbdatabaseinput):
        conn = mysql.connector.connect(user=dbuserinput, password=dbpasswordinput, database=dbdatabaseinput)
        cursor = conn.cursor()
        cursor.execute('SELECT course.course_id, course.course_name, course.classroom, course.course_time ' +
                        'FROM enroll LEFT JOIN student ON enroll.student_id = student.student_id ' +
                        'LEFT JOIN course ON enroll.course_id = course.course_id ' +
                        'WHERE student.student_id = %s And course.course_date = %s', [loginUserId, dateSelected])
        results = cursor.fetchall()
        print(results)
        for result in results:
            classTime = str(result[3]).split(':').pop(0) + ':' + str(result[3]).split(':').pop(1)
            item = customListWidgetItem(str(result[1]), str(result[2]) + ' ' + classTime, result[0])
            self.coursesListWidget.addItem(item)
            self.coursesListWidget.setItemWidget(item, item.widget)
        cursor.close()
        conn.close()
        




if __name__ == '__main__':
    app = QApplication(sys.argv)
    dbuserinput = sys.argv[1] # database username
    dbpasswordinput = sys.argv[2] # database password
    dbdatabaseinput = sys.argv[3] # database name
    window = CourseTimetableWindow(1, dbuserinput, dbpasswordinput, dbdatabaseinput) # 1 is for demo, please change it to the real login user id 
    window.setWindowTitle('Intelligent Course Management System')
    window.setFixedSize(920, 477)
    window.show()
    sys.exit(app.exec_())
