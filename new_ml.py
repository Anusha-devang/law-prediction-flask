import pandas as pd

class LawPredictor:

    def train(self, file):
        self.data = pd.read_csv(file)

    def predict(self, text):

        if "fraud" in text.lower():
            return {
                "law": "IPC 420",
                "outcome": "Guilty"
            }

        elif "theft" in text.lower():
            return {
                "law": "IPC 379",
                "outcome": "Guilty"
            }

        else:
            return {
                "law": "IPC 323",
                "outcome": "Not Guilty"
            }