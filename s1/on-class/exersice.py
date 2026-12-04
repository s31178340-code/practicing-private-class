# a=10
# while a>1:
#     print(a)
#     a = a-1



# javad is 13 and from tehran

# a= 'javad'+" is"+' 13'+' and'+' from'+' tehran'
# print(a)

# name= 'javad'
# age= 13
# domicile= 'tehran'
# b= f'{name} is {age} and from {domicile}'
# print(b)

from PySide6.QtWidgets import QApplication , QWidget , QLabel , QPushButton , QLineEdit , QHBoxLayout , QVBoxLayout
app=QApplication()
wgt=QWidget()
Lable_1=QLabel('name')
Lable_2=QLabel('color of product')
LINE_1=QLineEdit()
LINE_2=QLineEdit()
BUTTON=QPushButton('pushbutton')
H_1=QHBoxLayout()
H_2=QHBoxLayout()
V_1=QVBoxLayout()
H_1.addWidget(Lable_1)
H_1.addWidget(LINE_1)
H_2.addWidget(Lable_2)
H_2.addWidget(LINE_2)
V_1.addLayout(H_1)
V_1.addLayout(H_2)
V_1.addWidget(BUTTON)
wgt.setLayout(V_1)
def a():
    C= LINE_1.text()
    b= LINE_2.text()
    print(C,b)
    
    

BUTTON.clicked.connect(a)

wgt.show()
app.exec()



# info={'category':'digital' , 'Name':'Ali'}
# print(info['category'])
# info['origin']='Iran'





File=open('D:/code/practicing-private-class/s1/on-class/new.txt' , 'a   ')
File.write("alireza")