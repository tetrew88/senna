"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeComparisonEvents.graphicThemeEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeEqualityChecked
    target = GraphicThemeTarget()
