"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeCloned
    target = GraphicThemeTarget()
