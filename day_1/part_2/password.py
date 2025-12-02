class Password:
    def __init__(self, size=100, start_position=50):
        self.size = size
        self.current = start_position
        self.zero_count = 0

    def move_right(self, steps):
        start = self.current
        end = start + steps

        passes = end // self.size
        self.zero_count += passes

        self.current = end % self.size

    def move_left(self, steps):
        start = self.current
        end = start - steps

        if end < 0:
            passes = (-end - 1) // self.size + 1
            self.zero_count += passes

        self.current = end % self.size

    def get_zero_count(self):
        return self.zero_count
