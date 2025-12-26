import PyQt6
from datetime import datetime
from PyQt6.QtWidgets import QMainWindow, QApplication, QTableWidgetItem, QMessageBox, QInputDialog
import sys

from bd.db_connect import Database
from interface.client_ui import Ui_MainWindow
from windows.edit_zakaz_window import EditZakaz
from windows.zakaz_dialog import AddZakaz


class ClientWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, client_id):
        super().__init__()
        self.setupUi(self)
        self.db=Database()

        self.client_id=client_id

        self.show_flowers(None)
        self.show_client_orders(None)
        self.pushButton.clicked.connect(self.search_category)
        self.pushButton_3.clicked.connect(self.filter_by_date)
        self.btn_add_order.clicked.connect(self.add_new_order)
        self.btn_delete.clicked.connect(self.delete_order)
        self.btn_edit.clicked.connect(self.edit_order)
        self.load_to_combo_statuses()
        self.pushButton_2.clicked.connect(self.filter_by_status)



    def show_flowers(self, data):

        if data is None:
            flowers=self.db.get_data_flowers()

        else:
            flowers=data

        self.tableWidget_catalog.setRowCount(len(flowers))

        for i, b in enumerate(flowers):
            for j, field in enumerate(['cat_name', 'prod_name', 'price', 'units']):
                self.tableWidget_catalog.setItem(i, j, QTableWidgetItem(str(b.get(field, ''))))

        header=self.tableWidget_catalog.horizontalHeader()
        header.setSectionResizeMode(PyQt6.QtWidgets.QHeaderView.ResizeMode.Stretch)






    def show_client_orders(self, data):
        if data is None:
            if self.client_id:
                orders=self.db.get_data_orders_by_client(self.client_id)
            else:
                orders=[]
        else:
            orders=data

        self.tableWidget_orders.setRowCount(len(orders))

        for i, b in enumerate(orders):
            for j, field in enumerate(['id', 'prod_name', 'quantity', 'name', 'order_date', 'delivery_date', 'status', 'total_amount']):
                self.tableWidget_orders.setItem(i, j, QTableWidgetItem(str(b.get(field, ''))))

        header=self.tableWidget_orders.horizontalHeader()
        header.setSectionResizeMode(PyQt6.QtWidgets.QHeaderView.ResizeMode.Stretch)




    def search_category(self):
        search=self.lineEdit_category.text()
        data=self.db.get_data_flowers()

        filtered=[]
        for flowers in data:
            if search in (str(flowers.get('cat_name'))):
                filtered.append(flowers)

        self.show_flowers(filtered)


    def filter_by_date(self):
        load_data=self.db.get_data_orders()
        date_to_find=self.dateEdit.date().toPyDate()

        filtered_by_date=[]
        for item in load_data:
            date_str=item.get('delivery_date')
            date_obj=datetime.strptime(str(date_str), '%Y-%m-%d').date()
            if date_obj==date_to_find:
                filtered_by_date.append(item)

        self.show_client_orders(filtered_by_date)


    def load_to_combo_statuses(self):
        statuses=["в обработке", "принят", "выполнен", "отменен", "доставлен"]
        for statuss in statuses:
            self.comboBox.addItem(statuss)



    def filter_by_status(self):
        my_status=self.comboBox.currentText()
        all_data=self.db.get_data_orders()

        filtered_by_status=[]
        for order in all_data:
            if my_status in str(order.get('status')):
                filtered_by_status.append(order)

        self.show_client_orders(filtered_by_status)





    def add_new_order(self):
        window_add_order=AddZakaz(self.client_id)
        if window_add_order.exec():
            get_name=window_add_order.result_of_new_order['new_tovar']
            get_quantity=window_add_order.result_of_new_order['new_quantity']
            get_delivery=window_add_order.result_of_new_order['new_delivery']
            result=self.db.add_new_zakaz(self.client_id, get_name, get_delivery, get_quantity)

            if result:
                QMessageBox.information(self, "Успех", "Заявка отправлена")
                self.show_client_orders(None)
            else:
                QMessageBox.warning(self, "Ошибка", "Не удалось отправить заявку")


    def delete_order(self):
        id_order, ok = QInputDialog.getInt(
            self,
            "Удаление заказа",
            "Введите id заказа",
            min=1
        )

        if not ok:
            return

        result=self.db.delete_order(id_order)
        if result:
            QMessageBox.information(self, "Успех", "Заказ удален")
            self.show_client_orders(None)
        else:
            QMessageBox.warning(self, "Ошибка", "Не удалось удалить заказ")

    def edit_order(self):
        selected_row=self.tableWidget_orders.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите заказ для редактирования")
            return

        order_id = int(self.tableWidget_orders.item(selected_row, 0).text())# ID
        prod_name = self.tableWidget_orders.item(selected_row, 1).text()  # Название товара
        quantity = self.tableWidget_orders.item(selected_row, 2).text()  # Количество
        delivery_date_str = self.tableWidget_orders.item(selected_row, 5).text()  # Дата доставки

        # Нужно получить product_id для этого товара
        # Запрашиваем из БД
        flowers = self.db.get_data_flowers()
        product_id = None

        for flower in flowers:
            if flower.get('prod_name') == prod_name:
                product_id = flower.get('id')
                break

        # Если не нашли, создай метод в Database для получения product_id по order_id
        if not product_id:
            # Можно сделать отдельный запрос
            product_id = self.db.get_product_id_by_order(order_id)

        current_data = {
            'product_id': product_id,
            'quantity': quantity,
            'delivery_date': delivery_date_str
        }

        edit_dialog = EditZakaz(order_id=order_id, current_data=current_data)
        if edit_dialog.exec():
            QMessageBox.information(self, "Успех", "Изменено")
            self.show_client_orders(None)



if __name__=="__main__":
    app=QApplication(sys.argv)
    window=ClientWindow()
    window.show()
    sys.exit(app.exec())


