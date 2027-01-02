"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeOperationEvents.graphicThemeApplied import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeApplied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeApplied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeApplied
    target = GraphicThemeTarget()
