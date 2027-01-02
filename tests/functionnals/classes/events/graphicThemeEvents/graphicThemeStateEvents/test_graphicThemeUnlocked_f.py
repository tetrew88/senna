"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeUnlocked
    target = GraphicThemeTarget()
