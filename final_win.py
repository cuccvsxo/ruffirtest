from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
       QApplication, QWidget,
       QHBoxLayout, QVBoxLayout, QGridLayout,
       QGroupBox, QRadioButton,
       QPushButton, QLabel, QListWidget, QLineEdit)
      
from instr import *


class FinalWin(QWidget):
    def __init__(self, exp):
       ''' the window in which the survey is being conducted '''
       super().__init__()
       self.exp = exp

       # creating and configuring graphic elements:
       self.initUI()


       # sets what the window will look like (label, size, location)
       self.set_appear()
      
       # start:
       self.show()

    def results(self):
        self.exp.age = int (self.exp.age)
        if self.exp.age < 7:
          self.index=0
          return "there is no result for this age" 
        self.index = ((int(self.exp.test1) + int(self.exp.test2) + int(self.exp.test3)-200) / 10)
        if self.exp.age == 7 or self.exp.age == 8:
            if self.index > 21:
                return "low level of working heart"
            elif self.index <= 21 and self.index >= 17:
                return "average level of working heart"
            elif self.index < 17 and self.index >= 12:
                return "high level of working heart"
            elif self.index < 12 and self.index >= 6.5:
                return "very high level of working heart"   
            else:
                return "extremely high level of working heart"
        elif self.exp.age == 9 or self.exp.age == 10:
            if self.index > 19:
                return "low level of working heart"
            elif self.index <= 19 and self.index >= 15:
                return "average level of working heart"
            elif self.index < 15 and self.index >= 10:
                return "high level of working heart"
            elif self.index < 10 and self.index >= 4.5:
                return "very high level of working heart"   
            else:
                return "extremely high level of working heart"
    def initUI(self):
       ''' creates graphic elements '''
       self.workh_text = QLabel(txt_workheart + self.results())
       self.index_text = QLabel(txt_index + str(self.index))


       self.layout_line = QVBoxLayout()
       self.layout_line.addWidget(self.index_text, alignment = Qt.AlignCenter)
       self.layout_line.addWidget(self.workh_text, alignment = Qt.AlignCenter)        
       self.setLayout(self.layout_line)


    ''' sets what the window will look like (label, size, location) '''
    def set_appear(self):
       self.setWindowTitle(txt_finalwin)
       self.resize(win_width, win_height)
       self.move(win_x, win_y)

