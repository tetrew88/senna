"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeActivated
    target = GraphicThemeTarget()
