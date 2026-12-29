"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.banners.banner import *
from tests.commons.commonElementTests_s import *

class Test_banner_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the Banner

            heritage:
                CommonElementTests_s
    """

    coreClass = Banner
    values = {"bannerTitle": "Hello", "bannerIcon": "A", "bannerColor": "good"}
