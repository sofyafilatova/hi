import sys
from datetime import datetime
import PyQt6
from PyQt6.QtWidgets import QMainWindow, QApplication, QTableWidgetItem, QMessageBox, QInputDialog

from bd.db_connect import Database
from interface.seller_ui import Ui_MainWindow
from windows.add_client_dialog import AddClient
from windows.add_flower_dialog import AddFlower


class SellerWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.db = Database()

        self.show_clients(None)
        self.show_flowers(None)
        self.show_orders(None)

        self.btn_find_client.clicked.connect(self.filter_clients)
        self.btn_find_flower.clicked.connect(self.filter_flowers)
        self.btn_find_data.clicked.connect(self.filter_by_date_orders)
        self.btn_add_client.clicked.connect(self.add_client)
        self.btn_add_flower.clicked.connect(self.add_flower)
        self.btn_delete_client.clicked.connect(self.delete)


    def show_clients(self, data):
        if data is None:
            clients=self.db.get_data_clients()
        else:
            clients=data

        self.tableWidget_clients.setRowCount(len(clients))

        for i, b in enumerate(clients):
            for j, field in enumerate(['id', 'name', 'surname', 'email']):
                self.tableWidget_clients.setItem(i, j, QTableWidgetItem(str(b.get(field, ''))))

            header=self.tableWidget_clients.horizontalHeader()
            header.setSectionResizeMode(PyQt6.QtWidgets.QHeaderView.ResizeMode.Stretch)

    def show_flowers(self, data):

        if data is None:
            flowers=self.db.get_data_flowers()

        else:
            flowers=data

        self.tableWidget_flowers.setRowCount(len(flowers))

        for i, b in enumerate(flowers):
            for j, field in enumerate(['cat_name', 'prod_name', 'price', 'units']):
                self.tableWidget_flowers.setItem(i, j, QTableWidgetItem(str(b.get(field, ''))))

        header=self.tableWidget_flowers.horizontalHeader()
        header.setSectionResizeMode(PyQt6.QtWidgets.QHeaderView.ResizeMode.Stretch)



    def show_orders(self, data):
        if data is None:
            orders=self.db.get_data_orders()
        else:
            orders=data

        self.tableWidget_orders.setRowCount(len(orders))

        for i, b in enumerate(orders):
            for j, field in enumerate(['id', 'name', 'order_date', 'delivery_date', 'status', 'total_amount']):
                self.tableWidget_orders.setItem(i, j, QTableWidgetItem(str(b.get(field, ''))))

        header=self.tableWidget_orders.horizontalHeader()
        header.setSectionResizeMode(PyQt6.QtWidgets.QHeaderView.ResizeMode.Stretch)



    def filter_clients(self):
        search=self.lineEdit_fio_client.text().lower()
        data=self.db.get_data_clients()

        filtered=[]
        for clients in data:
            if search in str(clients.get('surname')).lower():
                filtered.append(clients)

        self.show_clients(filtered)



    def filter_flowers(self):
        all_data=self.db.get_data_flowers()
        search_flower=self.lineEdit_type_flower.text().lower()

        filtered_flowers=[]
        for flowers in all_data:
            if search_flower in (str(flowers.get('cat_name'))):
                filtered_flowers.append(flowers)

        self.show_flowers(filtered_flowers)


    def filter_by_date_orders(self):
        base_data=self.db.get_data_orders()
        date_to_find=self.dateEdit_order.date().toPyDate()

        filtered_orders=[]
        for item in base_data:
            date_str=item.get('order_date')
            date_obj=datetime.strptime(str(date_str), '%Y-%m-%d').date()
            if date_to_find==date_str:
                filtered_orders.append(item)

        self.show_orders(filtered_orders)

    def add_client(self):
        add_dialog=AddClient()
        if add_dialog.exec():
            name=add_dialog.result_of_add_client['new_name']
            surname = add_dialog.result_of_add_client['surname']
            email = add_dialog.result_of_add_client['email']

            result=self.db.add_new_client(name, surname, email)

            if result:
                QMessageBox.information(self, "Успех", "Клиент добавлен")
                self.show_clients(None)
            else:
                QMessageBox.warning(self, "Ошибка", "Не удалось добавить клиента")


    def add_flower(self):
        add_flower=AddFlower()
        if add_flower.exec():
            get_name=add_flower.result_new_flower['new_name']
            get_category=add_flower.result_new_flower['new_type']
            get_price=add_flower.result_new_flower['new_price']
            get_quantity=add_flower.result_new_flower['new_quantity']

            result=self.db.add_new_flower(get_name, get_category, get_price, get_quantity)

            if result:
                QMessageBox.information(self, "Успех", "Цветы добавлены")
                self.show_flowers(None)
            else:
                QMessageBox.warning(self, "Ошибка", "Не удалось добавить цветы")


    def delete(self):
        client_id, ok = QInputDialog.getInt(
            self,
            "Удаление",
            "Введите ID клиента",
            min=1
        )

        if not ok:
            return

        result=self.db.delete_client(client_id)
        if result:
            QMessageBox.information(self, "Успех", "Клиент удален")
            self.show_clients(None)
        else:
            QMessageBox.warning(self, "Ошибка", "Не удалось удалить клиента")

if __name__=="__main__":
    app=QApplication(sys.argv)
    window=SellerWindow()
    window.show()
    sys.exit(app.exec())


