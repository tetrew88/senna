"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeLocked
    target = GraphicThemeTarget()
