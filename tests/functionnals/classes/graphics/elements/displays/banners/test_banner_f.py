"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.banners.banner import *
from tests.commons.commonElementTests_f import *

class Test_banner_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the Banner

            heritage:
                CommonElementTests_f
    """

    coreClass = Banner
    values = {"bannerTitle": "Hello", "bannerIcon": "A", "bannerColor": "good"}
