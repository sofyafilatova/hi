import sys

from PyQt6.QtWidgets import QMainWindow, QApplication, QMessageBox
from bd.db_connect import Database
from interface.auth_ui import Ui_MainWindow
from windows.client_window import ClientWindow
from windows.seller_window import SellerWindow

class AuthWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.db=Database()

        self.seller_window=None

        self.btn_open.clicked.connect(self.on_clicked)
        self.btn_close.clicked.connect(self.close)
        self.comboBox_role.addItem("продавец")
        self.comboBox_role.addItem("клиент")
        self.comboBox_role.addItem("менеджер")

    def on_clicked(self):
        login=self.lineEdit_login.text()
        passw=self.lineEdit_passw.text()
        role_name=self.comboBox_role.currentText()

        result=self.db.auth(login, passw, role_name)
        if result is None:
            QMessageBox.warning(self, "Ошибка", "Неверные данные для входа")
        else:
            user_id = result.get('id')
            if role_name.lower()=="продавец":
                self.open_seller_window()
            else:
                self.open_client_window(user_id)


    def open_seller_window(self):
        self.window_seller=SellerWindow()
        self.window_seller.show()
        self.close()

    def open_client_window(self, client_id):
        self.client_window=ClientWindow(client_id=client_id)
        self.client_window.show()
        self.close()


if __name__=="__main__":
    app=QApplication(sys.argv)
    window=AuthWindow()
    window.show()
    sys.exit(app.exec())

