import sys

from PyQt6.QtWidgets import QDialog, QApplication, QMessageBox

from interface.zakaz_ui import Ui_Dialog
from bd.db_connect import Database

class AddZakaz(QDialog, Ui_Dialog):
    def __init__(self, client_id=None):
        super().__init__()
        self.setupUi(self)
        self.db=Database()

        self.client_id=client_id

        self.add_to_combobox_orders()
        self.pushButton.clicked.connect(self.make_order)


    def add_to_combobox_orders(self):
        orders=self.db.load_prod_to_combobox()
        for order in orders:
            self.comboBox_pr.addItem(f"{order['cat_name']} - {order['prod_name']}", order['id'])

    def make_order(self):
        new_tovar=self.comboBox_pr.currentData()
        new_quantity=self.lineEdit_quantity.text()
        new_delivery=self.dateEdit_delivery.date().toPyDate()

        if not new_tovar or not new_quantity or not new_delivery:
            QMessageBox.warning(self, "Ошибка", "Не введены все данные")
        else:
            self.result_of_new_order={
                'new_tovar': new_tovar,
                'new_quantity': new_quantity,
                'new_delivery': new_delivery
            }
            self.accept()
            return True


if __name__=="__main__":
    app=QApplication(sys.argv)
    window=AddZakaz()
    window.show()
    sys.exit(app.exec())


