"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeComparisonEvents.graphicThemeDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeDiffChecked
    target = GraphicThemeTarget()
