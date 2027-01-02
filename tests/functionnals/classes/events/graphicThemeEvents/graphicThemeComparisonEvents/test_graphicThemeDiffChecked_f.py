"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeComparisonEvents.graphicThemeDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeDiffChecked
    target = GraphicThemeTarget()
