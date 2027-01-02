"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeInitialized
    target = GraphicThemeTarget()
