"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeCloned
    target = GraphicThemeTarget()
