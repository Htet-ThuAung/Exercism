"""Designing a circular buffer, that uses a single,
fixed-size buffer as it were connected end-to-end"""
class BufferFullException(BufferError):
    """Exception raised when CircularBuffer is full.

    message: explanation of the error.

    """
    def __init__(self, message):
        """Initializing the buffer exception class"""
        super().__init__(message)
        self.message = message


class BufferEmptyException(BufferError):
    """Exception raised when CircularBuffer is empty.

    message: explanation of the error.

    """
    def __init__(self, message):
        """Initializing the buffer exception class"""
        super().__init__(message)
        self.message = message


class CircularBuffer:
    def __init__(self, capacity):
        self.capacity = capacity
        self.buffer = [None for _ in range(capacity)]
        self.write_offset = 0
        self.count = 0
        self.read_offset = 0

    def read(self):
        """Reading the data from the buffer"""
        if self.count == 0:
            raise BufferEmptyException("Circular buffer is empty")
        
        data = self.buffer[self.read_offset]
        self.buffer[self.read_offset] = None
        self.read_offset = (self.read_offset + 1) % self.capacity
        self.count -= 1
        return data


    def write(self, data):
        """Write data to the buffer"""
        if self.count == self.capacity:
            raise BufferFullException("Circular buffer is full")

        self.buffer[self.write_offset] = data
        self.write_offset = (self.write_offset + 1) % self.capacity
        self.count += 1
        return data


    def overwrite(self, data):
        """Overwritng the data"""
        if self.count < self.capacity:
            self.write(data)
            return
        else:
            self.buffer[self.write_offset] = data
            self.write_offset = (self.write_offset + 1) % self.capacity
            self.read_offset = (self.read_offset + 1) % self.capacity

    def clear(self):
        """Resetting the buffer"""
        self.buffer = [None for _ in range(self.capacity)]
        self.write_offset = 0
        self.read_offset = 0
        self.count = 0
