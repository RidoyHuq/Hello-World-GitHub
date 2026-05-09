import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QListWidget, QMessageBox
)


class EngineeringTaskManager(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Engineering Task Manager - To-Do List")

        layout = QVBoxLayout()

        # Input field
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Enter engineering task...")
        layout.addWidget(self.task_input)

        # Buttons row
        btn_layout = QHBoxLayout()

        self.add_btn = QPushButton("Add Task")
        self.remove_btn = QPushButton("Remove Task")
        self.done_btn = QPushButton("Mark Completed")

        btn_layout.addWidget(self.add_btn)
        btn_layout.addWidget(self.remove_btn)
        btn_layout.addWidget(self.done_btn)

        layout.addLayout(btn_layout)

        # Task list
        self.task_list = QListWidget()
        layout.addWidget(self.task_list)

        # Save/Load buttons
        file_layout = QHBoxLayout()
        self.save_btn = QPushButton("Save Tasks")
        self.load_btn = QPushButton("Load Tasks")

        file_layout.addWidget(self.save_btn)
        file_layout.addWidget(self.load_btn)

        layout.addLayout(file_layout)

        # Connections
        self.add_btn.clicked.connect(self.add_task)
        self.remove_btn.clicked.connect(self.remove_task)
        self.done_btn.clicked.connect(self.mark_done)
        self.save_btn.clicked.connect(self.save_tasks)
        self.load_btn.clicked.connect(self.load_tasks)

        self.setLayout(layout)

    def add_task(self):
        task = self.task_input.text().strip()
        if task == "":
            QMessageBox.warning(self, "Error", "Task cannot be empty.")
            return
        self.task_list.addItem(task)
        self.task_input.clear()

    def remove_task(self):
        selected = self.task_list.currentRow()
        if selected >= 0:
            self.task_list.takeItem(selected)
        else:
            QMessageBox.warning(self, "Error", "No task selected.")

    def mark_done(self):
        selected = self.task_list.currentItem()
        if selected:
            selected.setText(selected.text() + "  ✔ DONE")
        else:
            QMessageBox.warning(self, "Error", "No task selected.")

    def save_tasks(self):
        try:
            with open("tasks.txt", "w") as file:
                for i in range(self.task_list.count()):
                    file.write(self.task_list.item(i).text() + "\n")
            QMessageBox.information(self, "Saved", "Tasks saved successfully.")
        except:
            QMessageBox.warning(self, "Error", "Could not save tasks.")

    def load_tasks(self):
        try:
            with open("tasks.txt", "r") as file:
                self.task_list.clear()
                for line in file:
                    self.task_list.addItem(line.strip())
            QMessageBox.information(self, "Loaded", "Tasks loaded successfully.")
        except:
            QMessageBox.warning(self, "Error", "No saved file found.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = EngineeringTaskManager()
    window.show()
    sys.exit(app.exec())
