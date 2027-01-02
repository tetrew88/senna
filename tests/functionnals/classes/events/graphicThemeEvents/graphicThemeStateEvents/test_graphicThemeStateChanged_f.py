"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeStateChanged
    target = GraphicThemeTarget()
