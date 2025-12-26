import sys
from datetime import datetime

from PyQt6.QtCore import QDate
from PyQt6.QtWidgets import QDialog, QApplication, QMessageBox

from bd.db_connect import Database
from interface.edit_zakaz_ui import Ui_Dialog


class EditZakaz(QDialog, Ui_Dialog):
    def __init__(self, order_id, current_data=None):
        super().__init__()
        self.setupUi(self)
        self.db=Database()
        self.order_id=order_id

        self.pushButton.clicked.connect(self.save_changes)

        # в комбобокс
        self.load_products()
        # если предыдущ данные-заполн поля
        if current_data:
            self.fill_field(current_data)


    # в комбобокс
    def load_products(self):
        products=self.db.load_prod_to_combobox()
        for product in products:
            self.comboBox_pr.addItem(f"{product['cat_name']} - {product['prod_name']}", product['id'])
    # названия все из бд
    # поля текущими данными заказа/находим товар в списке и выбираем его
    def fill_field(self, data):
        for i in range(self.comboBox_pr.count()):
            if self.comboBox_pr.itemData(i)==data.get('product_id'):
                self.comboBox_pr.setCurrentIndex(i)
                break
        # заполняем количество
        self.lineEdit_quantity.setText(str(data.get('quantity', '')))
        # дата доставки
        date_str = str(data.get('delivery_date', ''))
        date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()
        self.dateEdit_delivery.setDate(
            QDate(date_obj.year, date_obj.month, date_obj.day))


    def save_changes(self):
        product_id = self.comboBox_pr.currentData()  # ID товара
        quantity = self.lineEdit_quantity.text()
        delivery_date = self.dateEdit_delivery.date().toPyDate()

        result = self.db.edit_zakaz(self.order_id, product_id, quantity, delivery_date)

        if result:
            QMessageBox.information(self, "Успех", "Заказ изменен")
            self.accept()
            return True
        else:
            QMessageBox.warning(self, "Ошибка", "Не удалось изменить заказ")
            return False



if __name__=="__main__":
    app=QApplication(sys.argv)
    window=EditZakaz()
    window.show()
    sys.exit(app.exec())


