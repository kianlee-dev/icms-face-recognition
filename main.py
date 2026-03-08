# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'main.ui'
#
# Created by: PyQt5 UI code generator 5.9.2
#
# WARNING! All changes made in this file will be lost!

from faces import faces
from PyQt5 import QtCore, QtGui, QtWidgets
from signup import *

class Ui_MainWindow(object):

    def facerecogn(self):
        faces(self)

    def signupWindow(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = Ui_SignupWindow()
        self.ui.setupUi(self.window)
        self.window.setWindowTitle("Intelligent Course Management System")
        self.window.show()

    def setupUi(self, MainWindow):
        MainWindow.setObjectName("Intelligent Course Management System")
        MainWindow.resize(982, 804)
        MainWindow.setStyleSheet("")
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.title = QtWidgets.QLabel(self.centralwidget)
        self.title.setGeometry(QtCore.QRect(180, 70, 641, 71))
        self.title.setStyleSheet("color:rgb(61, 61, 61); font-size:18pt;")
        self.title.setObjectName("title")
        self.nameLable = QtWidgets.QLabel(self.centralwidget)
        self.nameLable.setGeometry(QtCore.QRect(360, 300, 191, 31))
        self.nameLable.setStyleSheet("font-size:14pt; \n"
"color:rgb(238, 238, 238);")
        self.nameLable.setObjectName("nameLable")
        self.background = QtWidgets.QGraphicsView(self.centralwidget)
        self.background.setGeometry(QtCore.QRect(300, 230, 411, 411))
        self.background.setStyleSheet("background-color: rgb(54, 54, 54);")
        self.background.setObjectName("background")
        self.emailLine = QtWidgets.QLineEdit(self.centralwidget)
        self.emailLine.setGeometry(QtCore.QRect(360, 340, 251, 31))
        self.emailLine.setObjectName("emailLine")
        self.passwordLabel = QtWidgets.QLabel(self.centralwidget)
        self.passwordLabel.setGeometry(QtCore.QRect(360, 400, 121, 21))
        self.passwordLabel.setStyleSheet("font-size:14pt; \n"
"color:rgb(238, 238, 238);")
        self.passwordLabel.setObjectName("passwordLabel")
        self.passwordLine = QtWidgets.QLineEdit(self.centralwidget)
        self.passwordLine.setGeometry(QtCore.QRect(360, 440, 251, 31))
        self.passwordLine.setObjectName("passwordLine")
        self.loginButton = QtWidgets.QPushButton(self.centralwidget)
        self.loginButton.setGeometry(QtCore.QRect(550, 500, 91, 41))
        self.loginButton.setStyleSheet("background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(0, 189, 165, 255), stop:1 rgba(255, 255, 255, 255));\n"
"font-size: 12pt;\n"
"color: rgb(62, 62, 62);")
        self.loginButton.setObjectName("loginButton")
        self.facerecogButton = QtWidgets.QPushButton(self.centralwidget)
        self.facerecogButton.clicked.connect(MainWindow.close)
        self.facerecogButton.clicked.connect(self.facerecogn)
        self.facerecogButton.clicked.connect(QtWidgets.qApp.quit)
        self.facerecogButton.setGeometry(QtCore.QRect(360, 500, 171, 41))
        self.facerecogButton.setStyleSheet("background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(0, 189, 165, 255), stop:1 rgba(255, 255, 255, 255));\n"
"font-size: 12pt;\n"
"color: rgb(62, 62, 62);")
        self.facerecogButton.setObjectName("facerecogButton")
        self.signupButton = QtWidgets.QPushButton(self.centralwidget, clicked = lambda: self.signupWindow())
        self.signupButton.clicked.connect(MainWindow.close)
        self.signupButton.setGeometry(QtCore.QRect(410, 560, 191, 28))
        self.signupButton.setStyleSheet("font-size:10pt; \n"
"color:rgb(238, 238, 238);\n"
"background-color: rgb(54, 54, 54);")
        self.signupButton.setObjectName("signupButton")
        self.loginTitle = QtWidgets.QLabel(self.centralwidget)
        self.loginTitle.setGeometry(QtCore.QRect(450, 250, 71, 41))
        self.loginTitle.setStyleSheet("font-size:18pt; \n"
"color:rgb(238, 238, 238);")
        self.loginTitle.setObjectName("loginTitle")
        self.background.raise_()
        self.title.raise_()
        self.nameLable.raise_()
        self.emailLine.raise_()
        self.passwordLabel.raise_()
        self.passwordLine.raise_()
        self.loginButton.raise_()
        self.facerecogButton.raise_()
        self.signupButton.raise_()
        self.loginTitle.raise_()
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.title.setText(_translate("MainWindow", "Intelligient Course Management System (ICMS)"))
        self.nameLable.setText(_translate("MainWindow", "Username / Email"))
        self.passwordLabel.setText(_translate("MainWindow", "Password"))
        self.loginButton.setText(_translate("MainWindow", "Login"))
        self.facerecogButton.setText(_translate("MainWindow", "Face Recognition"))
        self.signupButton.setText(_translate("MainWindow", "Create new account"))
        self.loginTitle.setText(_translate("MainWindow", "Login"))

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.setWindowTitle("Intelligent Course Management System")
    MainWindow.show()
    sys.exit(app.exec_())

