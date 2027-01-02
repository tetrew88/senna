"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemePriorityChanged
    target = GraphicThemeTarget()
