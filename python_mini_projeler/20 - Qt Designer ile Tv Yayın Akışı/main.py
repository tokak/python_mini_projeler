# Qt arayüzünde TV yayın akışını listeye ekler

from PyQt5.QtWidgets import QApplication, QListWidget
import sys

app = QApplication(sys.argv)

liste = QListWidget()
liste.addItem("TRT 1 - Ana Haber")
liste.addItem("Kanal D - Dizi")
liste.addItem("ATV - Yarışma")
liste.addItem("FOX - Film")

liste.show()
sys.exit(app.exec_())
