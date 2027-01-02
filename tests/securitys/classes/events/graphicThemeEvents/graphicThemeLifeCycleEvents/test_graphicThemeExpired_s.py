"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeExpired
    target = GraphicThemeTarget()
