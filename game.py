import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel
from PyQt5.QtCore import Qt

class TicTacToeGame(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Игра в крестики-нолики на PyQt5. Лабораторная работа №5")
        self.setGeometry(800, 300, 600, 680)  # увеличен размер для кнопки
        self.buttons = []
        self.current_player = "X"
        self.move_count = 0  # счетчик ходов
        self.create_buttons()
        
        # статус под игровым полем
        self.status_label = QLabel(self)
        self.status_label.setGeometry(0, 600, 600, 30)
        self.status_label.setAlignment(Qt.AlignCenter)
        
        # кнопка новой игры
        self.new_game_button = QPushButton("Новая игра", self)
        self.new_game_button.setGeometry(200, 635, 200, 30)
        self.new_game_button.clicked.connect(self.new_game)
    
    def create_buttons(self):
        for row in range(3):
            row_buttons = []
            for col in range(3):
                button = QPushButton(self)
                button.setText("")
                button.setGeometry(col * 200, row * 200, 200, 200)
                button.clicked.connect(self.on_click)
                row_buttons.append(button)
            self.buttons.append(row_buttons)
    
    def on_click(self):
        button = self.sender()
        if button.text() == "":
            button.setText(self.current_player)
            self.move_count += 1
            self.check_winner()
            self.switch_player()
    
    def check_winner(self):
        for i in range(3):
            # проверка строки
            if self.buttons[i][0].text() == self.buttons[i][1].text() == self.buttons[i][2].text() != "":
                self.end_game(f"Победил {self.current_player}!")
                return
            # проверка столбца
            if self.buttons[0][i].text() == self.buttons[1][i].text() == self.buttons[2][i].text() != "":
                self.end_game(f"Победил {self.current_player}!")
                return
        
        # проверка диагоналей
        if self.buttons[0][0].text() == self.buttons[1][1].text() == self.buttons[2][2].text() != "":
            self.end_game(f"Победил {self.current_player}!")
            return
        if self.buttons[0][2].text() == self.buttons[1][1].text() == self.buttons[2][0].text() != "":
            self.end_game(f"Победил {self.current_player}!")
            return
        
        # проверка ничьей
        if self.move_count == 9:
            self.end_game("Ничья!")
    
    def end_game(self, message):
        self.status_label.setText(message)
        for row in self.buttons:
            for button in row:
                button.setEnabled(False)
    
    def switch_player(self):
        self.current_player = "O" if self.current_player == "X" else "X"
    
    def new_game(self):
        # очищаем 
        for row in self.buttons:
            for button in row:
                button.setText("")
                button.setEnabled(True)
        
        # сбрасываем переменные
        self.current_player = "X"
        self.move_count = 0
        self.status_label.setText("")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TicTacToeGame()
    window.show()
    sys.exit(app.exec_())