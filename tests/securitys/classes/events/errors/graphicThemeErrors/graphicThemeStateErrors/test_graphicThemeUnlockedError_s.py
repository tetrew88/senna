"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeUnlockedError
    target = GraphicThemeTarget()
