"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeExpired
    target = GraphicThemeTarget()
