from PySide6.QtWidgets import (QPushButton, QProgressBar, QMainWindow, 
                               QLineEdit, QApplication, QLabel,  
                               QWidget, QStackedWidget, QFormLayout,
                               QVBoxLayout, QHBoxLayout, QSlider, 
                               QRadioButton, QMessageBox)

import sys
from PySide6.QtCore import Qt, QTimer, QSize
from PySide6.QtGui import QColor, QPalette, QPixmap
import random
from qt_material import *

class Color(QWidget):
    def __init__(self, color):
        super().__init__()

        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor(color))
        self.setPalette(palette)

class SetUp(QWidget):
    def __init__(self):
        super().__init__()

        title = QLabel("The World Of Warriors")
        font = title.font()
        font.setPointSize(30)
        font.setFamily("Algerian")
        title.setFont(font)  
        title.setStyleSheet("""text-decoration: underline;
                                font-family: Algerian;
                                font-size: 30px;""")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout = QVBoxLayout()
        layout1 = QFormLayout()
        layout2 = QFormLayout()
        layout3 = QFormLayout()

        self.user = QLineEdit()
        self.user.setMaxLength(20)
        self.user.setPlaceholderText("Maximum of 20 characters")

        self.rank = QLineEdit()
        self.rank.setMaxLength(1)

        self.difficulty = QSlider(Qt.Orientation.Horizontal)
        self.difficulty.setRange(0, 75)
        self.difficulty.setValue(10)
        self.difficulty.setSingleStep(5)
        self.difficulty.valueChanged.connect(self.set_difficulty)

        self.text_difficulty = QLabel("Easy")
        self.text_difficulty.setStyleSheet("""font-size: 17px;
                                           font-weight: 500px;""")

        char_setup = QLabel("Choose your Character")
        self.Goku = QRadioButton("Goku")
        self.Goku.setChecked(True)
        self.Vegeta = QRadioButton("Vegeta")
        self.Beerus = QRadioButton("Beerus")
        self.Piccolo = QRadioButton("Piccolo")
        self.start = QPushButton("Begin")

        layout.addWidget(title)
        layout.addWidget(QLabel())
        layout1.addRow("Enter your username", self.user)
        layout.addLayout(layout1)
        layout3.addRow("Enter your rank (F-S)", self.rank)
        layout.addLayout(layout3)
        layout.addWidget(self.text_difficulty)
        layout2.addRow("Set Difficulty", self.difficulty)
        layout.addLayout(layout2)
        layout.addWidget(char_setup)
        layout.addWidget(self.Goku)        
        layout.addWidget(self.Vegeta)
        layout.addWidget(self.Beerus)
        layout.addWidget(self.Piccolo)
        layout.addWidget(self.start)

        layout.setContentsMargins(150, 100, 150, 100)
            
        self.setLayout(layout)    

    def set_difficulty(self, value):
        if  0 <= value < 25:
            self.text_difficulty.setText("Easy")
        elif 25 <= value < 50:
            self.text_difficulty.setText("Medium")
        elif 50 <= value <= 75:
            self.text_difficulty.setText("Hard")

class Battle1(QMainWindow):
    def __init__(self):
        super().__init__()

        container = QWidget()
        self.setCentralWidget(container)

        layout = QVBoxLayout(container)
        layout1 = QHBoxLayout()
        layout2 = QHBoxLayout()
        layout3 = QHBoxLayout()
        layout4 = QHBoxLayout()

        self.menu = self.menuBar()
        self.cheats = self.menu.addMenu("Cheats")
        self.scam = self.cheats.addAction("Boost Stats")
        self.scam.triggered.connect(self.display_scam)

        self.greetings = QLabel("Hello")
        self.greetings.setStyleSheet("""font-size: 20px;
                                     font-weight: 300px;""")
        
        self.show_mode = QLabel("Mode:")
        self.show_mode.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.show_mode.setStyleSheet("""font-size: 23px;
                                     font-weight: 350px;""")

        font = self.greetings.font()
        font.setPointSize(20)
        self.greetings.setFont(font)

        self.fighters = QLabel("Goku vs Black Frieza")
        self.fighters.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.fighters.setStyleSheet("""font-size: 30px;
                                               font-family: Yu Gothic;""")

        self.user_name = QLabel("")
        font.setPointSize(15)
        self.user_name.setFont(font)
        self.enemy_text = QLabel("Enemy")
        self.enemy_text.setStyleSheet("""font-size: 20px;
                                      font-family: Yu Gothic;""")

        self.hp_bar = QProgressBar()
        self.hp_bar.setRange(0, 300)
        self.hp_bar.setValue(300)
        self.hp_bar.setFormat("%v hp left")

        name_of_chosen_character = QLabel("Goku:")
        name_of_chosen_character.setStyleSheet("""font-size: 25px;
                                               font-family: Impact;""")

        self.normal_attack = QPushButton("Kamehameha")
        self.normal_attack.clicked.connect(self.normal_attack_clicked)
        self.normal_attack_dmg = 20
        self.normal_attack_cooldown = 1000

        self.heal = QPushButton("Heal")
        self.heal.clicked.connect(self.normal_heal_clicked)
        self.health_gain = 55
        self.health_cooldown = 12000

        self.ult = QPushButton("Spirit Bomb")
        self.ult.clicked.connect(self.ult_attack_clicked)
        self.ult_dmg = 60
        self.ult_dmg_cooldown = 10000

        name_of_enemy = QLabel("Black Frieza:")
        name_of_enemy.setStyleSheet("""font-size: 25px;
                                        font-family: Impact;""")

        self.enemy_normal_attack = QPushButton("Death beam")
        self.enemy_normal_attack.setDisabled(True)
        self.enemy_normal_attack_dmg = 15

        self.enemy_heal = QPushButton("Heal")
        self.enemy_heal.setDisabled(True)
        self.enemy_health_gain = 30

        self.enemy_ult = QPushButton("Racism")
        self.enemy_ult.setDisabled(True)
        self.enemy_ult_dmg = 35

        self.narration = QLabel("")
        self.frieza_narration = QLabel("")
        self.narration.setStyleSheet("""font-size: 12px;""")
        self.frieza_narration.setStyleSheet("""font-size: 12px;""")

        self.enemy_hp_bar = QProgressBar()
        self.enemy_hp_bar.setRange(0, 200)
        self.enemy_hp_bar.setValue(200)
        self.enemy_hp_bar.setFormat("%v hp left")

        self.enemy_hp_set_color = 2/5*self.enemy_hp_bar.value()


        layout.addWidget(self.greetings)
        layout.addWidget(QLabel())
        layout.addWidget(self.show_mode)
        layout.addWidget(self.fighters)
        layout.addWidget(self.user_name)
        layout2.addWidget(name_of_chosen_character)
        layout2.addWidget(self.hp_bar)
        layout.addLayout(layout2)
        layout1.addWidget(self.normal_attack)
        layout1.addWidget(self.heal)
        layout1.addWidget(self.ult)
        layout.addLayout(layout1)
        layout.addWidget(self.narration)
        layout.addWidget(self.enemy_text)
        layout3.addWidget(name_of_enemy)
        layout3.addWidget(self.enemy_hp_bar)
        layout.addLayout(layout3)
        layout4.addWidget(self.enemy_normal_attack)
        layout4.addWidget(self.enemy_heal)
        layout4.addWidget(self.enemy_ult)
        layout.addLayout(layout4)
        layout.addWidget(QLabel(self.narration))
        layout.addWidget(QLabel(self.frieza_narration))
        self.setLayout(layout)
        layout.setContentsMargins(50, 50, 50, 50)

    def display_scam(self):
        msg = QMessageBox.critical(self, "Scammed", "You really thought that there were cheats", 
                                   buttons=QMessageBox.Yes | QMessageBox.No, 
                                    defaultButton=QMessageBox.Yes)


        
    
    def normal_attack_clicked_enabled(self): 
        self.normal_attack.setEnabled(True)

    def normal_heal_enabled(self):
        self.heal.setEnabled(True)

    def ult_attack_enabled(self):
        self.ult.setEnabled(True)

    def normal_attack_clicked(self): 
        self.narration.setText("Goku used a kamehameha")
        self.sender().setDisabled(True)
        if self.normal_attack_dmg > self.enemy_hp_bar.value():
            self.enemy_hp_bar.setValue(0)
        else:
            enemy_hp = self.enemy_hp_bar.value() - self.normal_attack_dmg
            self.enemy_hp_bar.setValue(enemy_hp)
            QTimer.singleShot(self.normal_attack_cooldown, self.normal_attack_clicked_enabled)
            if self.enemy_hp_bar.value() < self.enemy_hp_set_color:
                self.enemy_hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
            else:
                self.enemy_hp_bar.setStyleSheet("""
                                      QProgressBar{
                                      text-align: center;
                                      }
                                      QProgressBar::chunk
                                      {
                                      background-color: #448aff;
                                      }""")    

    def normal_heal_clicked(self):
        
        if self.hp_bar.value() + self.health_gain >= 300:
            self.narration.setText("Goku ate a senzu bean")
            self.sender().setDisabled(True)
            self.hp_bar.setMaximum(self.hp_bar.value()+self.health_gain)
            self.hp_bar.setValue(self.hp_bar.value()+self.health_gain)
            QTimer.singleShot(self.health_cooldown, self.normal_heal_enabled)
        else:
            self.narration.setText("Goku ate a senzu bean")
            self.sender().setDisabled(True)
            hp = self.hp_bar.value() + self.health_gain
            self.hp_bar.setValue(hp)  
            QTimer.singleShot(self.health_cooldown, self.normal_heal_enabled)
        if self.hp_bar.value() < 150:
            self.hp_bar.setStyleSheet("""
        QProgressBar {
            border: 1px solid black;
            text-align: center;
        }
        QProgressBar::chunk {
            background-color: red;
        }
    """)
        else:
            self.hp_bar.setStyleSheet("""
                                        QProgressBar{
                                        text-align: center;
                                        }
                                        QProgressBar::chunk
                                        {
                                        background-color: #448aff;
                                        }""")

    def ult_attack_clicked(self):
        self.narration.setText("Goku used a Spirit Bomb")
        self.sender().setDisabled(True)
        if self.ult_dmg > self.enemy_hp_bar.value():
            self.enemy_hp_bar.setValue(0)
        else:
            enemy_hp2 = self.enemy_hp_bar.value() - self.ult_dmg
            self.enemy_hp_bar.setValue(enemy_hp2) 
            QTimer.singleShot(self.ult_dmg_cooldown, self.ult_attack_enabled)
            if self.enemy_hp_bar.value() < self.enemy_hp_set_color:
                self.enemy_hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
            else:
                self.enemy_hp_bar.setStyleSheet("""
                                      QProgressBar{
                                      text-align: center;
                                      }
                                      QProgressBar::chunk
                                      {
                                      background-color: #448aff;
                                      }""")

    def frieza_normal_att(self):          
        self.narration.setText("Frieza used a Death beam")
        if self.enemy_normal_attack_dmg > self.hp_bar.value():
            self.hp_bar.setValue(0)
        else:
            hp_bar = self.hp_bar.value() - self.enemy_normal_attack_dmg
            self.hp_bar.setValue(hp_bar)
            if self.hp_bar.value() < 150:
                self.hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
            else:
                self.hp_bar.setStyleSheet("""
                                      QProgressBar{
                                      text-align: center;
                                      }
                                      QProgressBar::chunk
                                      {
                                      background-color: #448aff;
                                      }""")

    def frieza_heal(self):
        
        self.narration.setText("Frieza ate a senzu bean")
        hp = self.enemy_hp_bar.value() + self.enemy_health_gain
        self.enemy_hp_bar.setValue(hp)
        if self.enemy_hp_bar.value() < self.enemy_hp_set_color:
            self.enemy_hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
        else:
            self.enemy_hp_bar.setStyleSheet("""
                                      QProgressBar{
                                      text-align: center;
                                      }
                                      QProgressBar::chunk
                                      {
                                      background-color: #448aff;
                                      }""") 

    def frieza_ult_att(self):
        self.narration.setText("Frieza used RACISM")
        if self.enemy_ult_dmg > self.hp_bar.value():
            self.hp_bar.setValue(0)
        else:
            hp_bar = self.hp_bar.value() - self.enemy_ult_dmg
            self.hp_bar.setValue(hp_bar)
            if self.hp_bar.value() < 150:
                self.hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
            else:
                self.hp_bar.setStyleSheet("""
                                      QProgressBar{
                                      text-align: center;
                                      }
                                      QProgressBar::chunk
                                      {
                                      background-color: #448aff;
                                      }""")

class Battle2(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout1 = QHBoxLayout()
        layout2 = QHBoxLayout()
        layout3 = QHBoxLayout()
        layout4 = QHBoxLayout()

        self.greetings = QLabel("Hello")
        self.greetings.setStyleSheet("""font-size: 20px;
                                     font-weight: 300px;""")
        
        self.show_mode = QLabel("Mode:")
        self.show_mode.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.show_mode.setStyleSheet("""font-size: 23px;
                                     font-weight: 350px;""")

        font = self.greetings.font()
        font.setPointSize(20)
        self.greetings.setFont(font)

        self.fighters = QLabel("Vegeta vs Black Frieza")
        self.fighters.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.fighters.setStyleSheet("""font-size: 30px;
                                               font-family: Yu Gothic;""")

        self.user_name = QLabel("")
        font.setPointSize(15)
        self.user_name.setFont(font)
        self.enemy_text = QLabel("Enemy")
        self.enemy_text.setStyleSheet("""font-size: 20px;
                                      font-family: Yu Gothic;""")

        self.hp_bar = QProgressBar()
        self.hp_bar.setRange(0, 270)
        self.hp_bar.setValue(270)
        

        self.hp_bar.setFormat("%v hp left")

        name_of_chosen_character = QLabel("Vegeta:")
        name_of_chosen_character.setStyleSheet("""font-size: 25px;
                                               font-family: Impact;""")

        self.normal_attack = QPushButton("Final Flash")

        self.normal_attack.clicked.connect(self.normal_attack_clicked)
        self.normal_attack_dmg = 30
        self.normal_attack_cooldown = 1200

        self.heal = QPushButton("Heal")

        self.heal.clicked.connect(self.normal_heal_clicked)
        self.health_gain = 80
        self.health_cooldown = 10000

        self.ult = QPushButton("Final Explosion")

        self.ult.clicked.connect(self.ult_attack_clicked)
        self.ult_dmg = 140
        self.ult_dmg_cooldown = 45000

        name_of_enemy = QLabel("Black Frieza:")
        name_of_enemy.setStyleSheet("""font-size: 25px;
                                        font-family: Impact;""")

        self.enemy_normal_attack = QPushButton("Death beam")
        self.enemy_normal_attack.setDisabled(True)
        self.enemy_normal_attack_dmg = 15

        self.enemy_heal = QPushButton("Heal")
        self.enemy_heal.setDisabled(True)
        self.enemy_health_gain = 30

        self.enemy_ult = QPushButton("Racism")
        self.enemy_ult.setDisabled(True)
        self.enemy_ult_dmg = 35

        self.narration = QLabel("")
        self.frieza_narration = QLabel("")
        self.narration.setStyleSheet("""font-size: 12px;""")
        self.frieza_narration.setStyleSheet("""font-size: 12px;""")

        self.enemy_hp_bar = QProgressBar()
        self.enemy_hp_bar.setRange(0, 200)
        self.enemy_hp_bar.setValue(200)
        self.enemy_hp_bar.setFormat("%v hp left")
 
        self.enemy_hp_set_color = 2/5*self.enemy_hp_bar.value()


        layout.addWidget(self.greetings)
        layout.addWidget(QLabel())
        layout.addWidget(self.show_mode)
        layout.addWidget(self.fighters)
        layout.addWidget(self.user_name)
        layout2.addWidget(name_of_chosen_character)
        layout2.addWidget(self.hp_bar)
        layout.addLayout(layout2)
        layout1.addWidget(self.normal_attack)
        layout1.addWidget(self.heal)
        layout1.addWidget(self.ult)
        layout.addLayout(layout1)
        layout.addWidget(self.narration)
        layout.addWidget(self.enemy_text)
        layout3.addWidget(name_of_enemy)
        layout3.addWidget(self.enemy_hp_bar)
        layout.addLayout(layout3)
        layout4.addWidget(self.enemy_normal_attack)
        layout4.addWidget(self.enemy_heal)
        layout4.addWidget(self.enemy_ult)
        layout.addLayout(layout4)
        layout.addWidget(QLabel(self.narration))
        layout.addWidget(QLabel(self.frieza_narration))
        self.setLayout(layout)
        layout.setContentsMargins(50, 50, 50, 50)

    def normal_attack_clicked_enabled(self): 
        self.normal_attack.setEnabled(True)

    def normal_heal_enabled(self):
        self.heal.setEnabled(True)

    def ult_attack_enabled(self):
        self.ult.setEnabled(True)

    def normal_attack_clicked(self): 
        self.narration.setText("Vegeta used a Final Flash")
        self.sender().setDisabled(True)
        if self.normal_attack_dmg > self.enemy_hp_bar.value():
            self.enemy_hp_bar.setValue(0)
        else:
            enemy_hp = self.enemy_hp_bar.value() - self.normal_attack_dmg
            self.enemy_hp_bar.setValue(enemy_hp)
            QTimer.singleShot(self.normal_attack_cooldown, self.normal_attack_clicked_enabled)
            if self.enemy_hp_bar.value() < self.enemy_hp_set_color:
                self.enemy_hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
    
        background-color: red;
    }
""")
            else:
                self.enemy_hp_bar.setStyleSheet("""
                                      QProgressBar{
                                      text-align: center;
                                      }
                                      QProgressBar::chunk
                                      {
                                      background-color: #ffc107;
                                      }""")   
            

    def normal_heal_clicked(self):
        
        if self.hp_bar.value() + self.health_gain >= 300:
            self.narration.setText("Vegeta's Sayain Pride health boost")
            self.sender().setDisabled(True)
            self.hp_bar.setMaximum(self.hp_bar.value()+self.health_gain)
            self.hp_bar.setValue(self.hp_bar.value()+self.health_gain)
            QTimer.singleShot(self.health_cooldown, self.normal_heal_enabled)
        else:
            self.narration.setText("Vegeta's Sayain Pride health boost")
            self.sender().setDisabled(True)
            hp = self.hp_bar.value() + self.health_gain
            self.hp_bar.setValue(hp)  
            QTimer.singleShot(self.health_cooldown, self.normal_heal_enabled)
        if self.hp_bar.value() < 150:
            self.hp_bar.setStyleSheet("""
        QProgressBar {
            border: 1px solid black;
            text-align: center;
        }
        QProgressBar::chunk {
            background-color: red;
        }
    """)
        else:
            self.hp_bar.setStyleSheet("""
                                      QProgressBar{
                                      text-align: center;
                                      }
                                      QProgressBar::chunk
                                      {
                                      background-color: #ffc107;
                                      }""")   
        
    def ult_attack_clicked(self):
        self.narration.setText("Vegeta used a Final Explosion")
        self.sender().setDisabled(True)
        if self.ult_dmg > self.enemy_hp_bar.value():
            self.enemy_hp_bar.setValue(0)
        else:
            enemy_hp2 = self.enemy_hp_bar.value() - self.ult_dmg
            self.enemy_hp_bar.setValue(enemy_hp2) 
            QTimer.singleShot(self.ult_dmg_cooldown, self.ult_attack_enabled)
            if self.enemy_hp_bar.value() < self.enemy_hp_set_color:
                self.enemy_hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
            else:
                self.enemy_hp_bar.setStyleSheet("""
                                      QProgressBar{
                                      text-align: center;
                                      }
                                      QProgressBar::chunk
                                      {
                                      background-color: #ffc107;
                                      }""")   
 

    def frieza_normal_att(self):          
        self.narration.setText("Frieza used a Death beam")
        if self.enemy_normal_attack_dmg > self.hp_bar.value():
            self.hp_bar.setValue(0)
        else:
            hp_bar = self.hp_bar.value() - self.enemy_normal_attack_dmg
            self.hp_bar.setValue(hp_bar)
            if self.hp_bar.value() < 150:
                self.hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
            else:
                self.hp_bar.setStyleSheet("""
                                      QProgressBar{
                                      text-align: center;
                                      }
                                      QProgressBar::chunk
                                      {
                                      background-color: #ffc107;
                                      }""")   
    


    def frieza_heal(self):
        
        self.narration.setText("Frieza ate a senzu bean")
        hp = self.enemy_hp_bar.value() + self.enemy_health_gain
        self.enemy_hp_bar.setValue(hp)
        if self.enemy_hp_bar.value() < self.enemy_hp_set_color:
            self.enemy_hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
        else:
            self.enemy_hp_bar.setStyleSheet("""
                                      QProgressBar{
                                      text-align: center;
                                      }
                                      QProgressBar::chunk
                                      {
                                      background-color: #ffc107;
                                      }""")   
        
    def frieza_ult_att(self):
        self.narration.setText("Frieza used RACISM")
        if self.enemy_ult_dmg > self.hp_bar.value():
            self.hp_bar.setValue(0)
        else:
            hp_bar = self.hp_bar.value() - self.enemy_ult_dmg
            self.hp_bar.setValue(hp_bar)
            if self.hp_bar.value() < 150:
                self.hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
            else:
                self.hp_bar.setStyleSheet("""
                                      QProgressBar{
                                      text-align: center;
                                      }
                                      QProgressBar::chunk
                                      {
                                      background-color: #ffc107;
                                      }""")   


class Battle3(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout1 = QHBoxLayout()
        layout2 = QHBoxLayout()
        layout3 = QHBoxLayout()
        layout4 = QHBoxLayout()

        self.greetings = QLabel("Hello")
        self.greetings.setStyleSheet("""font-size: 20px;
                                     font-weight: 300px;""")
        
        self.show_mode = QLabel("Mode:")
        self.show_mode.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.show_mode.setStyleSheet("""font-size: 23px;
                                     font-weight: 350px;""")

        font = self.greetings.font()
        font.setPointSize(20)
        self.greetings.setFont(font)

        self.fighters = QLabel("Beerus vs Black Frieza")
        self.fighters.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.fighters.setStyleSheet("""font-size: 30px;
                                               font-family: Yu Gothic;""")

        self.user_name = QLabel("")
        font.setPointSize(15)
        self.user_name.setFont(font)
        self.enemy_text = QLabel("Enemy")
        self.enemy_text.setStyleSheet("""font-size: 20px;
                                      font-family: Yu Gothic;""")

        self.hp_bar = QProgressBar()
        self.hp_bar.setRange(0, 300)
        self.hp_bar.setValue(300)
        self.hp_bar.setStyleSheet("""QProgressBar{
                                        text-align: center;
                                                        }
                                        QProgressBar::chunk{
                                        background-color: #8A2BE2
                                                    }
                                        """)

        self.hp_bar.setFormat("%v hp left")

        name_of_chosen_character = QLabel("Beerus:")
        name_of_chosen_character.setStyleSheet("""font-size: 25px;
                                               font-family: Impact;""")

        self.normal_attack = QPushButton("Finger Beam")
        self.normal_attack.setStyleSheet("""QPushButton{
                                         color: #8A2BE2;
                                         border-radius: 4px;
                                         border: 2px solid #8A2BE2;
                                         }
                                         
                                         QPushButton:pressed{
                                         background-color: #9933CC;
                                         color: #31363b;
                                         }
                                         
                                         QPushButton:disabled{
                                         color: #444444;
                                         border: 2px solid #444444;
                                         background-color: #31363b;
                                         }""")
        self.normal_attack.clicked.connect(self.normal_attack_clicked)
        self.normal_attack_dmg = 35
        self.normal_attack_cooldown = 1000

        self.heal = QPushButton("Nap")
        self.heal.setStyleSheet("""QPushButton{
                                         color: #8A2BE2;
                                         border-radius: 4px;
                                         border: 2px solid #8A2BE2;
                                         }
                                         
                                         QPushButton:pressed{
                                         background-color: #9933CC;
                                         color: #31363b;
                                         }
                                         
                                         QPushButton:disabled{
                                         color: #444444;
                                         border: 2px solid #444444;
                                         background-color: #31363b;
                                         }""")
        self.heal.clicked.connect(self.normal_heal_clicked)
        self.health_gain = 130
        self.health_cooldown = 20000

        self.ult = QPushButton("Hakai")
        self.ult.setStyleSheet("""QPushButton{
                                         color: #8A2BE2;
                                         border-radius: 4px;
                                         border: 2px solid #8A2BE2;
                                         }
                                         
                                         QPushButton:pressed{
                                         background-color: #9933CC;
                                         color: #31363b;
                                         }
                                         
                                         QPushButton:disabled{
                                         color: #444444;
                                         border: 2px solid #444444;
                                         background-color: #31363b;
                                         }""")
        self.ult.clicked.connect(self.ult_attack_clicked)
        self.ult_dmg = 200
        self.ult_dmg_cooldown = 45000

        name_of_enemy = QLabel("Black Frieza:")
        name_of_enemy.setStyleSheet("""font-size: 25px;
                                        font-family: Impact;""")

        self.enemy_normal_attack = QPushButton("Death beam")
        self.enemy_normal_attack.setDisabled(True)
        self.enemy_normal_attack_dmg = 15

        self.enemy_heal = QPushButton("Heal")
        self.enemy_heal.setDisabled(True)
        self.enemy_health_gain = 30

        self.enemy_ult = QPushButton("Racism")
        self.enemy_ult.setDisabled(True)
        self.enemy_ult_dmg = 35

        self.narration = QLabel("")
        self.frieza_narration = QLabel("")
        self.narration.setStyleSheet("""font-size: 12px;""")
        self.frieza_narration.setStyleSheet("""font-size: 12px;""")

        self.enemy_hp_bar = QProgressBar()
        self.enemy_hp_bar.setRange(0, 200)
        self.enemy_hp_bar.setValue(200)
        self.enemy_hp_bar.setFormat("%v hp left")
        self.enemy_hp_bar.setStyleSheet("""QProgressBar{
                                        text-align: center;
                                                        }
                                        QProgressBar::chunk{
                                        background-color: #8A2BE2
                                                    }
                                        """)

        self.enemy_hp_set_color = 3/6*self.enemy_hp_bar.value()


        layout.addWidget(self.greetings)
        layout.addWidget(QLabel())
        layout.addWidget(self.show_mode)
        layout.addWidget(self.fighters)
        layout.addWidget(self.user_name)
        layout2.addWidget(name_of_chosen_character)
        layout2.addWidget(self.hp_bar)
        layout.addLayout(layout2)
        layout1.addWidget(self.normal_attack)
        layout1.addWidget(self.heal)
        layout1.addWidget(self.ult)
        layout.addLayout(layout1)
        layout.addWidget(self.narration)
        layout.addWidget(self.enemy_text)
        layout3.addWidget(name_of_enemy)
        layout3.addWidget(self.enemy_hp_bar)
        layout.addLayout(layout3)
        layout4.addWidget(self.enemy_normal_attack)
        layout4.addWidget(self.enemy_heal)
        layout4.addWidget(self.enemy_ult)
        layout.addLayout(layout4)
        layout.addWidget(QLabel(self.narration))
        layout.addWidget(QLabel(self.frieza_narration))
        self.setLayout(layout)
        layout.setContentsMargins(50, 50, 50, 50)

    def normal_attack_clicked_enabled(self): 
        self.normal_attack.setEnabled(True)

    def normal_heal_enabled(self):
        self.heal.setEnabled(True)

    def ult_attack_enabled(self):
        self.ult.setEnabled(True)

    def normal_attack_clicked(self): 
        self.narration.setText("Beerus used a Finger Beam")
        self.sender().setDisabled(True)
        if self.normal_attack_dmg > self.enemy_hp_bar.value():
            self.enemy_hp_bar.setValue(0)
        else:
            enemy_hp = self.enemy_hp_bar.value() - self.normal_attack_dmg
            self.enemy_hp_bar.setValue(enemy_hp)
            QTimer.singleShot(self.normal_attack_cooldown, self.normal_attack_clicked_enabled)
            if self.enemy_hp_bar.value() < self.enemy_hp_set_color:
                self.enemy_hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
            else:
                self.enemy_hp_bar.setStyleSheet("""
                                      QProgressBar{
                                      text-align: center;
                                      }
                                      QProgressBar::chunk
                                      {
                                      background-color: #8A2BE2;
                                      }""")    

    def normal_heal_clicked(self):
        
        if self.hp_bar.value() + self.health_gain >= 300:
            self.narration.setText("Beerus took a nap")
            self.sender().setDisabled(True)
            self.hp_bar.setMaximum(self.hp_bar.value()+self.health_gain)
            self.hp_bar.setValue(self.hp_bar.value()+self.health_gain)
            QTimer.singleShot(self.health_cooldown, self.normal_heal_enabled)
        else:
            self.narration.setText("Beerus took a nap")
            self.sender().setDisabled(True)
            hp = self.hp_bar.value() + self.health_gain
            self.hp_bar.setValue(hp)  
            QTimer.singleShot(self.health_cooldown, self.normal_heal_enabled)
        if self.hp_bar.value() < 150:
            self.hp_bar.setStyleSheet("""
        QProgressBar {
            border: 1px solid black;
            text-align: center;
        }
        QProgressBar::chunk {
            background-color: red;
        }
    """)
        else:
            self.hp_bar.setStyleSheet("""
                                        QProgressBar{
                                        text-align: center;
                                        }
                                        QProgressBar::chunk
                                        {
                                        background-color: #8A2BE2;
                                        }""")

    def ult_attack_clicked(self):
        self.narration.setText("Beerus used HAKAI")
        self.sender().setDisabled(True)
        if self.ult_dmg > self.enemy_hp_bar.value():
            self.enemy_hp_bar.setValue(0)
        else:
            enemy_hp2 = self.enemy_hp_bar.value() - self.ult_dmg
            self.enemy_hp_bar.setValue(enemy_hp2) 
            QTimer.singleShot(self.ult_dmg_cooldown, self.ult_attack_enabled)
            if self.enemy_hp_bar.value() < self.enemy_hp_set_color:
                self.enemy_hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
            else:
                self.enemy_hp_bar.setStyleSheet("""
                                      QProgressBar{
                                      text-align: center;
                                      }
                                      QProgressBar::chunk
                                      {
                                      background-color: #8A2BE2;
                                      }""")

    def frieza_normal_att(self):          
        self.narration.setText("Frieza used a Death beam")
        if self.enemy_normal_attack_dmg > self.hp_bar.value():
            self.hp_bar.setValue(0)
        else:
            hp_bar = self.hp_bar.value() - self.enemy_normal_attack_dmg
            self.hp_bar.setValue(hp_bar)
            if self.hp_bar.value() < 150:
                self.hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
            else:
                self.hp_bar.setStyleSheet("""
                                      QProgressBar{
                                      text-align: center;
                                      }
                                      QProgressBar::chunk
                                      {
                                      background-color: #8A2BE2;
                                      }""")

    def frieza_heal(self):
        
        self.narration.setText("Frieza ate a senzu bean")
        hp = self.enemy_hp_bar.value() + self.enemy_health_gain
        self.enemy_hp_bar.setValue(hp)
        if self.enemy_hp_bar.value() < self.enemy_hp_set_color:
            self.enemy_hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
        else:
            self.enemy_hp_bar.setStyleSheet("""
                                      QProgressBar{
                                      text-align: center;
                                      }
                                      QProgressBar::chunk
                                      {
                                      background-color: #8A2BE2;
                                      }""") 

    def frieza_ult_att(self):
        self.narration.setText("Frieza used RACISM")
        if self.enemy_ult_dmg > self.hp_bar.value():
            self.hp_bar.setValue(0)
        else:
            hp_bar = self.hp_bar.value() - self.enemy_ult_dmg
            self.hp_bar.setValue(hp_bar)
            if self.hp_bar.value() < 150:
                self.hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
            else:
                self.hp_bar.setStyleSheet("""
                                      QProgressBar{
                                      text-align: center;
                                      }
                                      QProgressBar::chunk
                                      {
                                      background-color: #8A2BE2;
                                      }""")

class Battle4(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout1 = QHBoxLayout()
        layout2 = QHBoxLayout()
        layout3 = QHBoxLayout()
        layout4 = QHBoxLayout()

        self.greetings = QLabel("Hello")
        self.greetings.setStyleSheet("""font-size: 20px;
                                     font-weight: 300px;""")
        
        self.show_mode = QLabel("Mode:")
        self.show_mode.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.show_mode.setStyleSheet("""font-size: 23px;
                                     font-weight: 350px;""")

        font = self.greetings.font()
        font.setPointSize(20)
        self.greetings.setFont(font)

        self.fighters = QLabel("Beerus vs Black Frieza")
        self.fighters.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.fighters.setStyleSheet("""font-size: 30px;
                                               font-family: Yu Gothic;""")

        self.user_name = QLabel("")
        font.setPointSize(15)
        self.user_name.setFont(font)
        self.enemy_text = QLabel("Enemy")
        self.enemy_text.setStyleSheet("""font-size: 20px;
                                      font-family: Yu Gothic;""")

        self.hp_bar = QProgressBar()
        self.hp_bar.setRange(0, 500)
        self.hp_bar.setValue(500)
        self.hp_bar.setStyleSheet("""QProgressBar{
                                        text-align: center;
                                                        }
                                        QProgressBar::chunk{
                                        background-color:  #00b000;
                                                    }
                                        """)

        self.hp_bar.setFormat("%v hp left")

        name_of_chosen_character = QLabel("Beerus:")
        name_of_chosen_character.setStyleSheet("""font-size: 25px;
                                               font-family: Impact;""")

        self.normal_attack = QPushButton("Special Beam Cannon")
        self.normal_attack.setStyleSheet("""QPushButton{
                                         color: #00d455;
                                         border-radius: 4px;
                                         border: 2px solid #00d455;
                                         }
                                         
                                         QPushButton:pressed{
                                         background-color:  #00b000;
                                         color: #31363b;
                                         }
                                         
                                         QPushButton:disabled{
                                         color: #444444;
                                         border: 2px solid #444444;
                                         background-color: #31363b;
                                         }""")
        self.normal_attack.clicked.connect(self.normal_attack_clicked)
        self.normal_attack_dmg = 60
        self.normal_attack_cooldown = 500

        self.heal = QPushButton("Regenerate")
        self.heal.setStyleSheet("""QPushButton{
                                         color: #00d455;
                                         border-radius: 4px;
                                         border: 2px solid #00d455;
                                         }
                                         
                                         QPushButton:pressed{
                                         background-color:  #00b000;
                                         color: #31363b;
                                         }
                                         
                                         QPushButton:disabled{
                                         color: #444444;
                                         border: 2px solid #444444;
                                         background-color: #31363b;
                                         }""")
        
        self.heal.clicked.connect(self.normal_heal_clicked)
        self.health_gain = 999
        self.health_cooldown = 5000

        self.ult = QPushButton("AURA FARM")
        self.ult.setStyleSheet("""QPushButton{
                                         color: #00d455;
                                         border-radius: 4px;
                                         border: 2px solid #00d455;
                                         }
                                         
                                         QPushButton:pressed{
                                         background-color:  #00b000;
                                         color: #31363b;
                                         }
                                         
                                         QPushButton:disabled{
                                         color: #444444;
                                         border: 2px solid #444444;
                                         background-color: #31363b;
                                         }""")
        self.ult.clicked.connect(self.ult_attack_clicked)
        self.ult_dmg = 9001
        self.ult_dmg_cooldown = 1000

        name_of_enemy = QLabel("Black Frieza:")
        name_of_enemy.setStyleSheet("""font-size: 25px;
                                        font-family: Impact;""")

        self.enemy_normal_attack = QPushButton("Death beam")
        self.enemy_normal_attack.setDisabled(True)
        self.enemy_normal_attack_dmg = 15

        self.enemy_heal = QPushButton("Heal")
        self.enemy_heal.setDisabled(True)
        self.enemy_health_gain = 30

        self.enemy_ult = QPushButton("Racism")
        self.enemy_ult.setDisabled(True)
        self.enemy_ult_dmg = 35

        self.narration = QLabel("")
        self.frieza_narration = QLabel("")
        self.narration.setStyleSheet("""font-size: 12px;""")
        self.frieza_narration.setStyleSheet("""font-size: 12px;""")

        self.enemy_hp_bar = QProgressBar()
        self.enemy_hp_bar.setRange(0, 200)
        self.enemy_hp_bar.setValue(200)
        self.enemy_hp_bar.setFormat("%v hp left")
        self.enemy_hp_bar.setStyleSheet("""QProgressBar{
                                        text-align: center;
                                                        }
                                        QProgressBar::chunk{
                                        background-color:  #00b000;
                                                    }
                                        """)

        self.enemy_hp_set_color = 3/6*self.enemy_hp_bar.value()


        layout.addWidget(self.greetings)
        layout.addWidget(QLabel())
        layout.addWidget(self.show_mode)
        layout.addWidget(self.fighters)
        layout.addWidget(self.user_name)
        layout2.addWidget(name_of_chosen_character)
        layout2.addWidget(self.hp_bar)
        layout.addLayout(layout2)
        layout1.addWidget(self.normal_attack)
        layout1.addWidget(self.heal)
        layout1.addWidget(self.ult)
        layout.addLayout(layout1)
        layout.addWidget(self.narration)
        layout.addWidget(self.enemy_text)
        layout3.addWidget(name_of_enemy)
        layout3.addWidget(self.enemy_hp_bar)
        layout.addLayout(layout3)
        layout4.addWidget(self.enemy_normal_attack)
        layout4.addWidget(self.enemy_heal)
        layout4.addWidget(self.enemy_ult)
        layout.addLayout(layout4)
        layout.addWidget(QLabel(self.narration))
        layout.addWidget(QLabel(self.frieza_narration))
        self.setLayout(layout)
        layout.setContentsMargins(50, 50, 50, 50)

    def normal_attack_clicked_enabled(self): 
        self.normal_attack.setEnabled(True)

    def normal_heal_enabled(self):
        self.heal.setEnabled(True)

    def ult_attack_enabled(self):
        self.ult.setEnabled(True)

    def normal_attack_clicked(self): 
        self.narration.setText("Piccolo used a special beam cannon")
        self.sender().setDisabled(True)
        if self.normal_attack_dmg > self.enemy_hp_bar.value():
            self.enemy_hp_bar.setValue(0)
        else:
            enemy_hp = self.enemy_hp_bar.value() - self.normal_attack_dmg
            self.enemy_hp_bar.setValue(enemy_hp)
            QTimer.singleShot(self.normal_attack_cooldown, self.normal_attack_clicked_enabled)
            if self.enemy_hp_bar.value() < self.enemy_hp_set_color:
                self.enemy_hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
            else:
                self.enemy_hp_bar.setStyleSheet("""QProgressBar{
                                        text-align: center;
                                                        }
                                        QProgressBar::chunk{
                                        background-color:  #00b000;
                                                    }
                                        """) 

    def normal_heal_clicked(self):
        self.narration.setText("Piccolo regenerated")
        if self.hp_bar.value() + self.health_gain >= 300:
            self.sender().setDisabled(True)
            self.hp_bar.setMaximum(self.hp_bar.value()+self.health_gain)
            self.hp_bar.setValue(self.hp_bar.value()+self.health_gain)
            QTimer.singleShot(self.health_cooldown, self.normal_heal_enabled)
        else:
            self.sender().setDisabled(True)
            hp = self.hp_bar.value() + self.health_gain
            self.hp_bar.setValue(hp)  
            QTimer.singleShot(self.health_cooldown, self.normal_heal_enabled)
        if self.hp_bar.value() < 150:
            self.hp_bar.setStyleSheet("""
        QProgressBar {
            border: 1px solid black;
            text-align: center;
        }
        QProgressBar::chunk {
            background-color: red;
        }
    """)
        else:
            self.hp_bar.setStyleSheet("""QProgressBar{
                                        text-align: center;
                                                        }
                                        QProgressBar::chunk{
                                        background-color:  #00b000;
                                                    }
                                        """)

    def ult_attack_clicked(self):
        self.narration.setText("IT'S OVER 9000")
        self.narration.setStyleSheet("""font-size: 25px;""")
        self.sender().setDisabled(True)
        if self.ult_dmg > self.enemy_hp_bar.value():
            self.enemy_hp_bar.setValue(0)
        else:
            enemy_hp2 = self.enemy_hp_bar.value() - self.ult_dmg
            self.enemy_hp_bar.setValue(enemy_hp2) 
            QTimer.singleShot(self.ult_dmg_cooldown, self.ult_attack_enabled)
            if self.enemy_hp_bar.value() < self.enemy_hp_set_color:
                self.enemy_hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
            else:
                self.enemy_hp_bar.setStyleSheet("""QProgressBar{
                                        text-align: center;
                                                        }
                                        QProgressBar::chunk{
                                        background-color:  #00b000;
                                                    }
                                        """)

    def frieza_normal_att(self):          
        self.narration.setText("Frieza used a Death beam")
        if self.enemy_normal_attack_dmg > self.hp_bar.value():
            self.hp_bar.setValue(0)
        else:
            hp_bar = self.hp_bar.value() - self.enemy_normal_attack_dmg
            self.hp_bar.setValue(hp_bar)
            if self.hp_bar.value() < 150:
                self.hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
            else:
                self.hp_bar.setStyleSheet("""QProgressBar{
                                        text-align: center;
                                                        }
                                        QProgressBar::chunk{
                                        background-color:  #00b000;
                                                    }
                                        """)

    def frieza_heal(self):
        
        self.narration.setText("Frieza ate a senzu bean")
        hp = self.enemy_hp_bar.value() + self.enemy_health_gain
        self.enemy_hp_bar.setValue(hp)
        if self.enemy_hp_bar.value() < self.enemy_hp_set_color:
            self.enemy_hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
        else:
            self.enemy_hp_bar.setStyleSheet("""QProgressBar{
                                        text-align: center;
                                                        }
                                        QProgressBar::chunk{
                                        background-color:  #00b000;
                                                    }
                                        """)

    def frieza_ult_att(self):
        self.narration.setText("Frieza used RACISM")
        if self.enemy_ult_dmg > self.hp_bar.value():
            self.hp_bar.setValue(0)
        else:
            hp_bar = self.hp_bar.value() - self.enemy_ult_dmg
            self.hp_bar.setValue(hp_bar)
            if self.hp_bar.value() < 150:
                self.hp_bar.setStyleSheet("""
    QProgressBar {
        border: 1px solid black;
        text-align: center;
    }
    QProgressBar::chunk {
        background-color: red;
    }
""")
            else:
                self.hp_bar.setStyleSheet("""QProgressBar{
                                        text-align: center;
                                                        }
                                        QProgressBar::chunk{
                                        background-color:  #00b000;
                                                    }
                                        """)
       
class End(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()
        layout1 = QHBoxLayout()
        layout2 = QHBoxLayout()

        layout.setContentsMargins(140, 55, 140, 55)
        self.spacing = QLabel("")
        self.spacing.hide()
        self.frieza_win_image = random.choice([ "FriezaSmirk.webp", "FriezaVictory.jfif"])
        self.frieza_lose_image = random.choice(["FriezaDefeat1.jfif", "FriezaDefeat2.jfif", "FriezaDefeat1.jfif"])

        self.frieza_lose = QLabel("")
        self.frieza_lose.setScaledContents(True)
        self.frieza_lose.setPixmap(QPixmap(self.frieza_lose_image))
        self.frieza_lose.setFixedSize(QSize(520, 395))
        self.frieza_lose.setAlignment(Qt.AlignCenter)

        self.frieza_win = QLabel("")
        self.frieza_win.setPixmap(QPixmap(self.frieza_win_image))
        self.frieza_win.setScaledContents(True)
        self.frieza_win.setFixedSize(QSize(520, 395))
        self.frieza_win.setAlignment(Qt.AlignCenter)

        self.frieza_lose.hide()
        self.frieza_win.hide()

        self.win_text = QLabel("Victory! You win")
        self.win_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.frieza_lose_text = QLabel("Frieza: HOW DID I, FRIEZA, LOSE TO YOU?!?!?")
        self.frieza_lose_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.rank_is_s = QLabel("You are now Worthy of S-rank")

        self.rank_is_s.hide()

        self.lose_text = QLabel("Defeat! You Died")
        self.lose_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.frieza_win_text = QLabel("Frieza: HAHAHA, you really thought that I Frieza could be beat!")
        self.frieza_win_text.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.win_text.hide()
        self.lose_text.hide()
        self.frieza_lose_text.hide()
        self.frieza_win_text.hide()

        self.win_text.setStyleSheet("""font-size: 50px;
                                       color: green;
                                       font-family: Impact;
                                    text-decoration: underline""")
        
        self.lose_text.setStyleSheet("""font-size: 55px;
                                    color: red;
                                    font-family: Chiller;""")
        
        self.rank_is_s.setStyleSheet("""font-size: 27px;
                                    font-weight: 275px;""")

        self.frieza_win_text.setStyleSheet("""font-family: Chiller;
                                           font-size: 45px;
                                           color: red;""")


        self.frieza_lose_text.setStyleSheet("""font-family: Tempus Sans ITC;
                                            color: green;
                                            font-size: 40px;""")
        
        layout.addWidget(self.win_text)
        layout.addWidget(self.lose_text)

        layout1.addWidget(self.spacing)
        layout1.addWidget(self.frieza_win)
        layout1.addWidget(self.spacing)
        layout.addLayout(layout1)

        layout2.addWidget(self.spacing)
        layout2.addWidget(self.frieza_lose)
        layout2.addWidget(self.spacing)
        layout.addLayout(layout2)

        layout.addWidget(self.frieza_win_text)
        layout.addWidget(self.frieza_lose_text)
        layout.addWidget(QLabel())
        layout.addWidget(self.rank_is_s)

        self.setLayout(layout)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.stack = QStackedWidget()
        self.setup = SetUp()
        self.battle1 = Battle1()
        self.battle2 = Battle2()
        self.battle3 = Battle3()
        self.battle4 = Battle4()
        self.end = End()

        self.stack.addWidget(self.setup)
        self.stack.addWidget(self.battle1)
        self.stack.addWidget(self.battle2)
        self.stack.addWidget(self.battle3)
        self.stack.addWidget(self.battle4)
        self.stack.addWidget(self.end)

        self.setCentralWidget(self.stack)

        app = QApplication.instance()
        apply_stylesheet(app, theme="dark_teal.xml")

        self.setup.start.clicked.connect(self.go_to_fight1)

        self.timer = QTimer()
            
    def go_to_fight1(self):
        if " " in self.setup.user.text():
            self.setup.user.setText("No spaces allowed")
        elif self.setup.rank.text().capitalize() not in ["S", "A", "B", "C", "D", "E", "F"] or self.setup.rank.text() == "":
            self.setup.rank.setPlaceholderText("Invalid Input")
        else:
            if self.setup.Vegeta.isChecked():
                self.stack.setCurrentIndex(2)
                app = QApplication.instance()
                apply_stylesheet(app, theme="dark_amber.xml")

                if self.setup.rank.text().capitalize() == "S" or self.setup.rank.text().capitalize() == "A":
                    self.battle2.greetings.setText(f"Hello '{self.setup.user.text()}'. Let's see if you are worthy of Rank-{self.setup.rank.text().capitalize()} in {self.setup.text_difficulty.text()} mode")
                else:
                    self.battle2.greetings.setText(f"Hello '{self.setup.user.text()}' of Class Rank-{self.setup.rank.text().capitalize()}")
                
                difficulty = self.setup.text_difficulty.text()
                if difficulty == "Hard":
                    self.battle2.enemy_hp_bar.setRange(0, 450)
                    self.battle2.enemy_hp_bar.setValue(450)
                    self.battle2.enemy_normal_attack_dmg = 20
                    self.battle2.enemy_ult_dmg = 55
                    self.battle2.enemy_health_gain = 45
                    timer_speed = 850        
                    self.battle2.show_mode.setText("Mode: Hard")
                    self.battle2.fighters.setText("Vegeta (boosted) vs Black Frieza")
                    self.battle2.ult_dmg_cooldown = 15000

                elif difficulty == "Easy":
                    timer_speed = 1500
                    self.battle2.show_mode.setText("Mode: Easy")
                    self.battle2.ult.setEnabled(False)
                    self.battle2.health_gain = 50

                elif difficulty == "Medium":
                    self.battle2.enemy_hp_bar.setRange(0, 300)
                    self.battle2.enemy_hp_bar.setValue(300)
                    self.battle2.enemy_normal_attack_dmg = 18
                    self.battle2.enemy_ult_dmg = 40
                    self.battle2.enemy_health_gain = 35
                    timer_speed = 1000
                    self.battle2.show_mode.setText("Mode: Medium")
                    self.battle2.ult_dmg = 70

                def loop_frieza_att():
                    if self.battle2.hp_bar.value() <= 0 or self.battle2.enemy_hp_bar.value() <= 0:
                        self.battle2.normal_attack.setDisabled(True)
                        self.battle2.heal.setDisabled(True)
                        self.battle2.ult.setDisabled(True)
                        self.timer.stop()
                        QTimer.singleShot(600, self.fight_end)
                    else:
                        chance = random.randint(1, 100)
                        
                        if difficulty == "Easy":
                            if chance <= 45:
                                self.battle2.frieza_normal_att()
                            elif chance <= 55:
                                self.battle2.frieza_heal()
                            elif chance <= 65:
                                self.battle2.frieza_ult_att()
                        elif difficulty == "Medium":
                            if chance <= 50:
                                self.battle2.frieza_normal_att()
                            elif chance <= 73:
                                self.battle2.frieza_heal()
                            elif chance <= 83:
                                self.battle2.frieza_ult_att()

                        elif difficulty == "Hard":
                        
                            if chance <= 30 and self.battle2.enemy_hp_bar.value() < 75:
                                self.battle2.frieza_heal()

                            if chance <= 50:      
                                self.battle2.frieza_normal_att()
                            elif chance <= 75:    
                                self.battle2.frieza_heal()
                            elif chance <= 90:
                                self.battle2.frieza_ult_att()


                self.timer.timeout.connect(loop_frieza_att)
                self.timer.start(timer_speed)

            elif self.setup.Beerus.isChecked():
                self.stack.setCurrentIndex(3)
                app = QApplication.instance()
                apply_stylesheet(app, theme="dark_purple.xml")

                if self.setup.rank.text().capitalize() == "S" or self.setup.rank.text().capitalize() == "A":
                    self.battle3.greetings.setText(f"Hello '{self.setup.user.text()}'. Let's see if you are worthy of Rank-{self.setup.rank.text().capitalize()} in {self.setup.text_difficulty.text()} mode")
                else:
                    self.battle3.greetings.setText(f"Hello '{self.setup.user.text()}' of Class Rank-{self.setup.rank.text().capitalize()}")
                
                difficulty = self.setup.text_difficulty.text()
                if difficulty == "Hard":
                    self.battle3.enemy_hp_bar.setRange(0, 450)
                    self.battle3.enemy_hp_bar.setValue(450)
                    self.battle3.enemy_normal_attack_dmg = 20
                    self.battle3.enemy_ult_dmg = 55
                    self.battle3.enemy_health_gain = 45
                    timer_speed = 850        
                    self.battle3.show_mode.setText("Mode: Hard")
                    self.battle3.normal_attack_cooldown = 1000
                    self.battle3.health_cooldown = 20000
                    self.battle3.ult_dmg_cooldown = 22000

                elif difficulty == "Easy":
                    timer_speed = 1500
                    self.battle3.show_mode.setText("Mode: Easy")
                    self.battle3.fighters.setText("Beerus (nerfed) vs Black Frieza")
                    self.battle3.normal_attack_dmg = 25
                    self.battle3.ult_dmg = 100
                    self.battle3.ult_dmg_cooldown = 20000
                    self.battle3.health_cooldown = 250000
                elif difficulty == "Medium":
                    self.battle3.enemy_hp_bar.setRange(0, 300)
                    self.battle3.enemy_hp_bar.setValue(300)
                    self.battle3.enemy_normal_attack_dmg = 18
                    self.battle3.enemy_ult_dmg = 40
                    self.battle3.enemy_health_gain = 35
                    timer_speed = 1000
                    self.battle3.show_mode.setText("Mode: Medium")
                    self.battle3.fighters.setText("Beerus (nerfed) vs Black Frieza")
                    self.battle3.normal_attack_dmg = 25
                    self.battle3.ult_dmg = 100
                    self.battle3.ult_dmg_cooldown = 20000
                    self.battle3.health_cooldown = 250000

                def loop_frieza_att():
                    if self.battle3.hp_bar.value() <= 0 or self.battle3.enemy_hp_bar.value() <= 0:
                        self.battle3.normal_attack.setDisabled(True)
                        self.battle3.heal.setDisabled(True)
                        self.battle3.ult.setDisabled(True)
                        self.timer.stop()
                        QTimer.singleShot(600, self.fight_end)
                    else:
                        chance = random.randint(1, 100)
                        
                        if difficulty == "Easy":
                            if chance <= 45:
                                self.battle3.frieza_normal_att()
                            elif chance <= 55:
                                self.battle3.frieza_heal()
                            elif chance <= 65:
                                self.battle3.frieza_ult_att()
                        elif difficulty == "Medium":
                            if chance <= 50:
                                self.battle3.frieza_normal_att()
                            elif chance <= 73:
                                self.battle3.frieza_heal()
                            elif chance <= 83:
                                self.battle3.frieza_ult_att()

                        elif difficulty == "Hard":
                        
                            if chance <= 30 and self.battle3.enemy_hp_bar.value() < 75:
                                self.battle3.frieza_heal()

                            if chance <= 50:      
                                self.battle3.frieza_normal_att()
                            elif chance <= 75:    
                                self.battle3.frieza_heal()
                            elif chance <= 90:
                                self.battle3.frieza_ult_att()


                self.timer.timeout.connect(loop_frieza_att)
                self.timer.start(timer_speed)

            elif self.setup.Piccolo.isChecked():
                self.stack.setCurrentIndex(4)
                app = QApplication.instance()
                apply_stylesheet(app, theme="dark_lightgreen.xml")

                if self.setup.rank.text().capitalize() == "S" or self.setup.rank.text().capitalize() == "A":
                    self.battle4.greetings.setText(f"Hello '{self.setup.user.text()}'. Let's see if you are worthy of Rank-{self.setup.rank.text().capitalize()} in {self.setup.text_difficulty.text()} mode")
                else:
                    self.battle4.greetings.setText(f"Hello '{self.setup.user.text()}' of Class Rank-{self.setup.rank.text().capitalize()}")
                
                difficulty = self.setup.text_difficulty.text()
                if difficulty == "Hard":
                    self.battle4.enemy_hp_bar.setRange(0, 450)
                    self.battle4.enemy_hp_bar.setValue(450)
                    self.battle4.enemy_normal_attack_dmg = 20
                    self.battle4.enemy_ult_dmg = 55
                    self.battle4.enemy_health_gain = 45
                    timer_speed = 850        
                    self.battle4.show_mode.setText("Mode: Hard")
                    self.battle4.fighters.setText("Piccolo (0.1%) vs Black Frieza")

                elif difficulty == "Easy":
                    timer_speed = 1500
                    self.battle4.show_mode.setText("Mode: Easy")
                    self.battle4.health_gain = 50
                    self.battle4.fighters.setText("Piccolo (0.1%) vs Black Frieza")

                elif difficulty == "Medium":
                    self.battle4.enemy_hp_bar.setRange(0, 300)
                    self.battle4.enemy_hp_bar.setValue(300)
                    self.battle4.enemy_normal_attack_dmg = 18
                    self.battle4.enemy_ult_dmg = 40
                    self.battle4.enemy_health_gain = 35
                    timer_speed = 1000
                    self.battle4.show_mode.setText("Mode: Medium")
                    self.battle4.fighters.setText("Piccolo (0.1%) vs Black Frieza")

                def loop_frieza_att():
                    if self.battle4.hp_bar.value() <= 0 or self.battle4.enemy_hp_bar.value() <= 0:
                        self.battle4.normal_attack.setDisabled(True)
                        self.battle4.heal.setDisabled(True)
                        self.battle4.ult.setDisabled(True)
                        self.timer.stop()
                        QTimer.singleShot(600, self.fight_end)
                    else:
                        chance = random.randint(1, 100)
                        
                        if difficulty == "Easy":
                            if chance <= 45:
                                self.battle4.frieza_normal_att()
                            elif chance <= 55:
                                self.battle4.frieza_heal()
                            elif chance <= 65:
                                self.battle4.frieza_ult_att()
                        elif difficulty == "Medium":
                            if chance <= 50:
                                self.battle4.frieza_normal_att()
                            elif chance <= 73:
                                self.battle4.frieza_heal()
                            elif chance <= 83:
                                self.battle4.frieza_ult_att()

                        elif difficulty == "Hard":
                        
                            if chance <= 30 and self.battle4.enemy_hp_bar.value() < 75:
                                self.battle4.frieza_heal()

                            if chance <= 50:      
                                self.battle4.frieza_normal_att()
                            elif chance <= 75:    
                                self.battle4.frieza_heal()
                            elif chance <= 90:
                                self.battle4.frieza_ult_att()


                self.timer.timeout.connect(loop_frieza_att)
                self.timer.start(timer_speed)

            else:
                self.stack.setCurrentIndex(1)
                app = QApplication.instance()
                apply_stylesheet(app, theme="dark_blue.xml")

                if self.setup.rank.text().capitalize() == "S" or self.setup.rank.text().capitalize() == "A":
                    self.battle1.greetings.setText(f"Hello '{self.setup.user.text()}'. Let's see if you are worthy of Rank-{self.setup.rank.text().capitalize()} in {self.setup.text_difficulty.text()} mode")
                else:
                    self.battle1.greetings.setText(f"Hello '{self.setup.user.text()}' of Class Rank-{self.setup.rank.text().capitalize()}")
                
                difficulty = self.setup.text_difficulty.text()
                if difficulty == "Easy":
                    timer_speed = 1500
                    self.battle1.show_mode.setText("Mode: Easy")
                elif difficulty == "Medium":
                    self.battle1.enemy_hp_bar.setRange(0, 300)
                    self.battle1.enemy_hp_bar.setValue(300)
                    self.battle1.enemy_normal_attack_dmg = 18
                    self.battle1.enemy_ult_dmg = 40
                    self.battle1.enemy_health_gain = 35
                    timer_speed = 1000
                    self.battle1.show_mode.setText("Mode: Medium")
                elif difficulty == "Hard":
                    self.battle1.ult_dmg = 85
                    self.battle1.health_gain = 100
                    self.battle1.enemy_hp_bar.setRange(0, 450)
                    self.battle1.enemy_hp_bar.setValue(450)
                    self.battle1.enemy_normal_attack_dmg = 20
                    self.battle1.enemy_ult_dmg = 55
                    self.battle1.enemy_health_gain = 45
                    timer_speed = 850        
                    self.battle1.show_mode.setText("Mode: Hard")

                    self.battle1.fighters.setText("Goku (boosted) vs Black Frieza")
                    self.battle1.health_gain = 110
                    self.battle1.health_cooldown = 9000
                    self.battle1.ult_dmg = 120
                def loop_frieza_att():
                    if self.battle1.hp_bar.value() <= 0 or self.battle1.enemy_hp_bar.value() <= 0:
                        self.battle1.normal_attack.setDisabled(True)
                        self.battle1.heal.setDisabled(True)
                        self.battle1.ult.setDisabled(True)
                        self.timer.stop()
                        QTimer.singleShot(600, self.fight_end)
                    else:
                        chance = random.randint(1, 100)
                        
                        if difficulty == "Easy":
                            if chance <= 45:
                                self.battle1.frieza_normal_att()
                            elif chance <= 55:
                                self.battle1.frieza_heal()
                            elif chance <= 65:
                                self.battle1.frieza_ult_att()
                        elif difficulty == "Medium":
                            if chance <= 50:
                                self.battle1.frieza_normal_att()
                            elif chance <= 73:
                                self.battle1.frieza_heal()
                            elif chance <= 83:
                                self.battle1.frieza_ult_att()

                        elif difficulty == "Hard":
                        
                            if chance <= 30 and self.battle1.enemy_hp_bar.value() < 75:
                                self.battle1.frieza_heal()

                            if chance <= 50:      
                                self.battle1.frieza_normal_att()
                            elif chance <= 75:    
                                self.battle1.frieza_heal()
                            elif chance <= 90:
                                self.battle1.frieza_ult_att()

                self.timer.timeout.connect(loop_frieza_att)
                self.timer.start(timer_speed)

    def fight_end(self):
        self.stack.setCurrentIndex(5)
        app = QApplication.instance()
        apply_stylesheet(app, theme="dark_teal.xml")


        if self.battle1.enemy_hp_bar.value() <= 0 or self.battle2.enemy_hp_bar.value() <= 0 or self.battle3.enemy_hp_bar.value() <= 0 or self.battle4.enemy_hp_bar.value() <= 0:
            self.end.spacing.show()
            self.end.win_text.show()
            self.end.frieza_lose.show()
            self.end.frieza_lose_text.show()
            if self.setup.text_difficulty.text() == "Hard":
                self.end.rank_is_s.show()
            if self.setup.Piccolo.isChecked():
                self.end.rank_is_s.setText("Of course Piccolo will win")
        elif self.battle1.hp_bar.value() <= 0 or self.battle2.hp_bar.value() <= 0 or self.battle3.hp_bar.value() <= 0 or self.battle4.hp_bar.value() <= 0:
            self.end.spacing.show()
            self.end.lose_text.show()
            self.end.frieza_win.show()
            self.end.frieza_win_text.show()
            if self.setup.text_difficulty.text() == "Easy":
                self.end.rank_is_s.setText("You are now F-rank. How did you lose in Easy mode😂")
                self.end.rank_is_s.show()

 
app = QApplication(sys.argv)

window = MainWindow()
window.show()
app.exec()

