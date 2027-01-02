"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeComparisonEvents.graphicThemeComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeComparisonEvent
    target = GraphicThemeTarget()
