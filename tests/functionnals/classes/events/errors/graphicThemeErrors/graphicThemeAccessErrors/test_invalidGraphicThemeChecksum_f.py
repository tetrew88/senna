"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAccessErrors.invalidGraphicThemeChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidGraphicThemeChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidGraphicThemeChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidGraphicThemeChecksum
    target = GraphicThemeTarget()
