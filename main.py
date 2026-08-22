from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6 import uic
import sys

class TrangChu(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Trang Chủ")
        self.setGeometry(200, 200, 800, 600)
        
class DangNhap(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("vd3.ui", self)
        self.pushButton.clicked.connect(self.xu_ly_dang_nhap)

    # Khai báo hàm xử lý khi nút được bấm
    def xu_ly_dang_nhap(self):
        username = self.lineEdit.text()
        password = self.lineEdit_2.text()

        msg_box = QMessageBox(self)
        msg_box.setStyleSheet("background-color: #F8F2EC; color: #356a9c")
        
        # Kiểm tra tài khoản
        if username == "admin@example.com" and password == "admin":
            self.home = TrangChu()
            self.home.show()
            self.close()
        else:
            # Đăng nhập thất bại -> Báo lỗi
            msg_box.setWindowTitle("Lỗi")
            msg_box.setIcon(QMessageBox.Icon.Warning)
            msg_box.setText("Vui lòng kiểm tra và nhập lại thông tin đăng nhập")
            msg_box.exec()

    def keyPressEvent(self, event):
            # Kiểm tra nếu phím vừa nhấn là Esc
            if event.key() == Qt.Key.Key_Escape:
                self.close()  # Đóng cửa sổ
                
    

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = DangNhap()
    window.show()
    app.exec()