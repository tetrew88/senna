"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeAccessEvents.graphicThemeInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeInspected
    target = GraphicThemeTarget()
