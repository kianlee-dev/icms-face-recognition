import sys
import datetime
import mysql.connector
from PyQt5.uic import loadUi
from PyQt5 import QtWidgets
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import QDialog, QApplication,QWidget
import gui

class LoginHistoryWidget(QWidget):
    closeRequest = pyqtSignal()
    def __init__(self,id, user, pw, db):
        super(LoginHistoryWidget, self).__init__()
        self.id = id
        self.user = user
        self.pw = pw
        self.db = db
        loadUi("login_history.ui", self)
        self.tableWidget.setColumnWidth(0,177)
        self.tableWidget.setColumnWidth(1,177)
        self.tableWidget.setColumnWidth(2,177)
        self.tableWidget.setColumnWidth(3,177)
        self.pushButton.clicked.connect(self.back)
        self.pushButton.clicked.connect(self.closeRequest)
        self.load()
        
    def load(self):
        conn = mysql.connector.connect(user = self.user, password = self.pw, database = self.db)
        cursor = conn.cursor()
        cursor.execute('SELECT loginhistory.login_date, loginhistory.login_time, loginhistory.logout_time FROM loginhistory '
                       +'WHERE loginhistory.student_id = ' + str(self.id))
        results = cursor.fetchall()
        self.tableWidget.setRowCount(len(results))
        index = 0
        for result in results:
            self.tableWidget.setItem(index,0,QtWidgets.QTableWidgetItem(str(result[0])))
            self.tableWidget.setItem(index,1,QtWidgets.QTableWidgetItem(str(result[1])))
            self.tableWidget.setItem(index,2,QtWidgets.QTableWidgetItem(str(result[2])))
            self.tableWidget.setItem(index,3,QtWidgets.QTableWidgetItem(str(result[2]-result[1])))
            index += 1      
        cursor.close()
        conn.close()        
        
    def back(self):
        window = gui.CourseTimetableWindow(self.id, self.user, self.pw, self.db) 
        window.setWindowTitle('Intelligent Course Management System')
        window.setFixedSize(920, 477)
        window.show()      

class LoginHistoryWindow(QtWidgets.QStackedWidget):
    def __init__(self,id,user,pw,db):
        super().__init__()
        self.id = id
        self.user = user
        self.pw = pw
        self.db = db
        self.wid = LoginHistoryWidget(self.id, self.user, self.pw, self.db)
        self.addWidget(self.wid)
        self.wid.closeRequest.connect(self.close)
        self.setFixedSize(750,570)
        self.setWindowTitle('Intelligent Course Management System')
        
    
        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    dbuserinput = sys.argv[1] # database username
    dbpasswordinput = sys.argv[2] # database password
    dbdatabaseinput = sys.argv[3] # database name
    window = LoginHistoryWindow(1,dbuserinput,dbpasswordinput,dbdatabaseinput)
    window.show()
    sys.exit(app.exec_())
