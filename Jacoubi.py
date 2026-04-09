# ==============================
# Jacobi Iteration Solver (FULL WORKING VERSION WITH STEPS)
# ==============================

import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLineEdit,
    QPushButton, QGridLayout, QTextEdit, QMessageBox
)

# -------- Jacobi Logic --------
def jacobi(A, b, x0, iterations=3):
    n = len(A)
    x = x0.copy()
    results = []

    for _ in range(iterations):
        x_new = [0]*n
        for i in range(n):
            s = 0
            for j in range(n):
                if i != j:
                    s += A[i][j] * x[j]
            x_new[i] = (b[i] - s) / A[i][i]
        results.append(x_new.copy())
        x = x_new

    return results


# -------- GUI App --------
class JacobiApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Jacobi Iteration Solver")
        self.setGeometry(200, 200, 600, 500)

        self.layout = QGridLayout()

        # Matrix inputs (A)
        self.matrix_inputs = [[QLineEdit() for _ in range(3)] for _ in range(3)]
        for i in range(3):
            for j in range(3):
                self.layout.addWidget(self.matrix_inputs[i][j], i, j)

        # Vector b
        self.b_inputs = [QLineEdit() for _ in range(3)]
        for i in range(3):
            self.layout.addWidget(self.b_inputs[i], i, 3)

        # Initial guess x0
        self.x0_inputs = [QLineEdit() for _ in range(3)]
        for i in range(3):
            self.layout.addWidget(self.x0_inputs[i], i, 4)

        # Solve button
        self.solve_btn = QPushButton("Solve")
        self.solve_btn.clicked.connect(self.solve)
        self.layout.addWidget(self.solve_btn, 4, 0, 1, 5)

        # Output
        self.output = QTextEdit()
        self.layout.addWidget(self.output, 5, 0, 1, 5)

        self.setLayout(self.layout)

        # Style
        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e2f;
                color: white;
                font-size: 14px;
            }
            QLineEdit {
                background-color: #2e2e3f;
                border: 1px solid #555;
                padding: 5px;
            }
            QPushButton {
                background-color: #4CAF50;
                padding: 10px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QTextEdit {
                background-color: #111;
            }
        """)

    # -------- Solve Function (STEP-BY-STEP OUTPUT) --------
    def solve(self):
        try:
            # Read inputs
            A = [[float(self.matrix_inputs[i][j].text()) for j in range(3)] for i in range(3)]
            b = [float(self.b_inputs[i].text()) for i in range(3)]
            x0 = [float(self.x0_inputs[i].text()) for i in range(3)]

            results = jacobi(A, b, x0, 3)

            self.output.clear()
            self.output.append("Jacobi Iteration Steps:\n")

            x_prev = x0

            for k, x_new in enumerate(results):
                self.output.append(f"Iteration {k+1}:")

                for i in range(3):
                    row_calc = f"x{i+1} = ( {b[i]}"
                    for j in range(3):
                        if i != j:
                            row_calc += f" - ({A[i][j]} * {x_prev[j]:.4f})"
                    row_calc += f" ) / {A[i][i]}"

                    self.output.append(row_calc)
                    self.output.append(f"x{i+1} = {x_new[i]:.4f}\n")

                self.output.append("----------------------")
                x_prev = x_new

        except Exception:
            QMessageBox.critical(self, "Error", "Invalid input. Please enter numbers only.")


# -------- Run App --------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = JacobiApp()
    window.show()
    sys.exit(app.exec_())
