import sys

from PyQt6.QtWidgets import QDialog, QApplication, QMessageBox

from interface.add_flower_ui import Ui_Dialog
from bd.db_connect import Database


class AddFlower(QDialog, Ui_Dialog):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.db=Database()

        self.add_flowers_to_combobox()
        self.btn_add_flower.clicked.connect(self.add_new_flower)
        self.btn_cancel.clicked.connect(self.close)

    def add_flowers_to_combobox(self):
        categories = self.db.load_for_comboBox()
        for category in categories:
            self.comboBox_type.addItem(category['cat_name'], category['id'])

    def add_new_flower(self):
        new_name=self.lineEdit_name.text()
        new_type=self.comboBox_type.currentData()
        new_price=self.lineEdit_price.text()
        new_quantity=self.lineEdit_quantity.text()

        if not new_name or new_type is None or not new_price or not new_quantity:
            QMessageBox.warning(self, "Ошибка", "Заполните все поля")
        else:
            self.result_new_flower={
                'new_name': new_name,
                'new_type': new_type,
                'new_price': new_price,
                'new_quantity': new_quantity
            }
            self.accept()
            return True


if __name__=="__main__":
    app=QApplication(sys.argv)
    window=AddFlower()
    window.show()
    sys.exit(app.exec())



