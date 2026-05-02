import unittest

from brinco.view import viewport


class ViewportTest(unittest.TestCase):
    def test_letterbox_keeps_everything_inside_the_window(self):
        for width, height in [(1000, 620), (620, 430), (401, 315), (1390, 560), (370, 720)]:
            with self.subTest(size=(width, height)):
                area = viewport((width, height))
                self.assertLessEqual(area.right, width)
                self.assertLessEqual(area.bottom, height)
                self.assertAlmostEqual(area.width / area.height, 1000 / 620, places=2)
