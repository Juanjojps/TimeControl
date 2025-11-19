# DI_U04_A02_01.py
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PySide6.QtCore import QTimer, QTime

class CronometroUI(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        self.setup_timer()
        
    def setup_ui(self):
        layout = QVBoxLayout()
        
        self.tiempo_label = QLabel("00:00:00.000")
        self.tiempo_label.setStyleSheet("font-size: 24px; font-weight: bold;")
        layout.addWidget(self.tiempo_label)
        
        self.iniciar_btn = QPushButton("Iniciar")
        self.iniciar_btn.clicked.connect(self.iniciar_cronometro)
        layout.addWidget(self.iniciar_btn)
        
        self.pausar_btn = QPushButton("Pausar")
        self.pausar_btn.clicked.connect(self.pausar_cronometro)
        self.pausar_btn.setEnabled(False)
        layout.addWidget(self.pausar_btn)
        
        self.reiniciar_btn = QPushButton("Reiniciar")
        self.reiniciar_btn.clicked.connect(self.reiniciar_cronometro)
        layout.addWidget(self.reiniciar_btn)
        
        self.setLayout(layout)
    
    def setup_timer(self):
        self.timer = QTimer()
        self.timer.timeout.connect(self.actualizar_tiempo)
        self.tiempo_transcurrido = 0
        self.corriendo = False
    
    def iniciar_cronometro(self):
        if not self.corriendo:
            self.timer.start(10)  # Actualizar cada 10ms
            self.corriendo = True
            self.iniciar_btn.setEnabled(False)
            self.pausar_btn.setEnabled(True)
    
    def pausar_cronometro(self):
        if self.corriendo:
            self.timer.stop()
            self.corriendo = False
            self.iniciar_btn.setEnabled(True)
            self.pausar_btn.setEnabled(False)
    
    def reiniciar_cronometro(self):
        self.timer.stop()
        self.tiempo_transcurrido = 0
        self.corriendo = False
        self.actualizar_display()
        self.iniciar_btn.setEnabled(True)
        self.pausar_btn.setEnabled(False)
    
    def actualizar_tiempo(self):
        self.tiempo_transcurrido += 10
        self.actualizar_display()
    
    def actualizar_display(self):
        horas = self.tiempo_transcurrido // 3600000
        minutos = (self.tiempo_transcurrido % 3600000) // 60000
        segundos = (self.tiempo_transcurrido % 60000) // 1000
        milisegundos = self.tiempo_transcurrido % 1000
        
        tiempo_str = f"{horas:02d}:{minutos:02d}:{segundos:02d}.{milisegundos:03d}"
        self.tiempo_label.setText(tiempo_str)