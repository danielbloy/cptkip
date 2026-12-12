# The desktop stand-in for neopixel.NeoPixel, used by cptkip.device.pixels when no
# pins are available. It lives in its own module so that its code and strings are
# never loaded into RAM on a microcontroller, where Pixels is always NeoPixel.

_OFF = (0, 0, 0)


class Pixels:
    """
    Desktop stand-in for neopixel.NeoPixel. It keeps the colour of each pixel so
    that animations, examples and tests can be checked without hardware. Colours
    are stored as given (brightness is not applied), as RGB tuples.
    """

    def __init__(self, pin, num_pixels: int, brightness: float,
                 auto_write: bool = True) -> None:
        self.pin = pin
        self.num_pixels = num_pixels
        self.brightness = brightness
        self.auto_write = auto_write
        self._pixels = [_OFF] * num_pixels

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.deinit()

    def deinit(self) -> None:
        pass

    def __len__(self):
        return self.num_pixels

    @property
    def n(self) -> int:
        return self.num_pixels

    def write(self) -> None:
        pass

    def show(self):
        pass

    @staticmethod
    def _to_tuple(color) -> tuple:
        if isinstance(color, int):
            return (color >> 16) & 0xFF, (color >> 8) & 0xFF, color & 0xFF
        return tuple(color)

    def fill(self, color):
        color = self._to_tuple(color)
        for i in range(self.num_pixels):
            self._pixels[i] = color

    def __setitem__(self, index, val):
        if isinstance(index, slice):
            for i, colour in zip(range(*index.indices(self.num_pixels)), val):
                self._pixels[i] = self._to_tuple(colour)
        else:
            self._pixels[index] = self._to_tuple(val)

    def __getitem__(self, index):
        return self._pixels[index]
