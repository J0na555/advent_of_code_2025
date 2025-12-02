class Password:
    def __init__(self, size = 100, start_position = 50):
        self.size = size
        self.current = start_position
        self.zero_count = 0

    def move_right(self,steps ):
        self.current = (self.current + steps) % self.size
        self.check_zero()
        return self.current

    def move_left(self, steps):
        self.current = (self.current - steps) % self.size
        self.check_zero()
        return self.current

    def check_zero(self):
        if self.current == 0:
            self.zero_count += 1 

    def get_zero_count(self):
        return self.zero_count


