"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeUnlocked
    target = GraphicThemeTarget()
