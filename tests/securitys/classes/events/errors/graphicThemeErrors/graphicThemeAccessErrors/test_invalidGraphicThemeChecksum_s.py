"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAccessErrors.invalidGraphicThemeChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidGraphicThemeChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidGraphicThemeChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidGraphicThemeChecksum
    target = GraphicThemeTarget()
