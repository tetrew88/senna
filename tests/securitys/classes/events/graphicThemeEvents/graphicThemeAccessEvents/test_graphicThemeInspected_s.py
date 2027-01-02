"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeAccessEvents.graphicThemeInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeInspected
    target = GraphicThemeTarget()
