import sys

from PyQt6.QtWidgets import QDialog, QApplication, QMessageBox

from bd.db_connect import Database
from interface.add_client_ui import Ui_Dialog


class AddClient(QDialog, Ui_Dialog):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.db=Database()

        self.pushButton_add_client.clicked.connect(self.add_client)
        self.pushButton.clicked.connect(self.close)

    def add_client(self):
        new_name=self.lineEdit_name.text()
        surname=self.lineEdit_surname.text()
        email=self.lineEdit_email.text()


        if not new_name or not surname or not email:
            QMessageBox.warning(self, "Ошибка", "Не введены все данные")
        else:
            self.result_of_add_client={
                'new_name': new_name,
                'surname': surname,
                'email': email
            }
            self.accept()
            return True


if __name__=="__main__":
    app=QApplication(sys.argv)
    window=AddClient()
    window.show()
    sys.exit(app.exec())