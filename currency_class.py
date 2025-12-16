class Currency:
    def __init__(self, code, name, rate):
        self.code = code
        self.name = name
        self.rate = rate

    def get_rate(self):
        return self.rate