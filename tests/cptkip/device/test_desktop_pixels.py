import cptkip.device.pixels as pixels
from cptkip.device._desktop_pixels import Pixels


class TestDesktopPixels:

    def test_pixels_uses_the_desktop_stand_in_without_pins(self):
        """
        With no pins, cptkip.device.pixels uses the stand-in from its own module, so
        the stand-in's code is never loaded on a microcontroller.
        """
        assert pixels.Pixels is Pixels

        strand = pixels.create(None, 3, 0.5)
        assert isinstance(strand, Pixels)
        assert strand[0] == (0, 0, 0)

    def test_stand_in_keeps_colours(self):
        strand = Pixels(None, 2, 1.0)
        strand[1] = 0x102030
        assert strand[1] == (0x10, 0x20, 0x30)
        strand.fill((1, 2, 3))
        assert strand[0:2] == [(1, 2, 3), (1, 2, 3)]
