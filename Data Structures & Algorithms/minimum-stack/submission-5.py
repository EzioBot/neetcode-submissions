class MinStack:

    def __init__(self):
        self.value = []
        self.min_value = []

    def push(self, val: int) -> None:
        self.value.append(val)

        if not self.min_value or val <= self.min_value[-1]:
            self.min_value.append(val)

    def pop(self) -> None:
        x = self.value.pop()

        if x == self.min_value[-1]:
            self.min_value.pop()

    def top(self) -> int:
        return self.value[-1]

    def getMin(self) -> int:
        return self.min_value[-1]