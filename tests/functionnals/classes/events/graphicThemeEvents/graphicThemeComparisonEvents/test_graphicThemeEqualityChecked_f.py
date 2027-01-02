"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeComparisonEvents.graphicThemeEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeEqualityChecked
    target = GraphicThemeTarget()
