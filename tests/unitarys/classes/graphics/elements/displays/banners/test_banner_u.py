"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.banners.banner import *
from tests.commons.commonElementTests_u import *

class Test_banner_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the Banner

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                place parts
    """

    coreClass = Banner
    values = {"bannerTitle": "Hello", "bannerIcon": "A", "bannerColor": "good"}
    badValues = {"bannerTitle": [1, None], "bannerIcon": [1, None], "bannerColor": ["#12", 1]}

    def test_place_parts(self):
        self.instance.displayText = "Text"
        self.instance.place_parts(400, 300)
        assert self.instance.get_part("title").elementArea[3] == GRAPHIC_BANNER_HEIGHT / 2
        left = self.instance.get_part("title").elementArea[0]
        self.instance.update({"displayText": "", "bannerIcon": ""})
        self.instance.place_parts(400, 300)
        assert self.instance.get_part("title").elementArea[3] == GRAPHIC_BANNER_HEIGHT
        assert self.instance.get_part("title").elementArea[0] == left - GRAPHIC_BANNER_HEIGHT
