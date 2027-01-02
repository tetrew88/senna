"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeStateChanged
    target = GraphicThemeTarget()
