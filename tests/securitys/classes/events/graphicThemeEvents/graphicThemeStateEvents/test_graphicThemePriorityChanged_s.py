"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemePriorityChanged
    target = GraphicThemeTarget()
