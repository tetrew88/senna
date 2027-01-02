"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeComparisonEvents.graphicThemeComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeComparisonEvent
    target = GraphicThemeTarget()
