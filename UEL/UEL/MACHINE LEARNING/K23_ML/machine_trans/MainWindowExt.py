
import requests

from machine_trans.MainWindow import Ui_MainWindow


class MainWindowExt(Ui_MainWindow):
    def setupUi(self, MainWindow):
        super().setupUi(MainWindow)
        self.MainWindow = MainWindow
        self.pushButton.clicked.connect(self.trans)

    def showWindow(self):
        self.MainWindow.show()

    def trans(self):
        text = self.lineEditText.text().strip()
        source_lang = self.comboBoxSource.currentText()
        target_lang = self.comboBoxTarget.currentText()

        if not text:
            self.labelResult.setText("Please enter text.")
            return

        try:
            url = f"https://lingva.ml/api/v1/{source_lang}/{target_lang}/{text}"
            response = requests.get(url, timeout=10)
            translated_text = response.json().get("translation", "")
            self.labelResult.setText(translated_text)
        except Exception as e:
            self.labelResult.setText(f"Error: {str(e)}")

        '''API_URL = "https://translation.googleapis.com/language/translate/v2"
        API_KEY = "......"   # 👉 thay bằng key thật của bạn

        params = {
            "q": text,
            "source": source_lang,
            "target": target_lang,
            "format": "text",
            "key": API_KEY
        }

        response = requests.post(API_URL, data=params, timeout=10)'''