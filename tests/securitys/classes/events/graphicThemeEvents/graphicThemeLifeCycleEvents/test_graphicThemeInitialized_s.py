"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeInitialized
    target = GraphicThemeTarget()
