"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeConformityChecked
    target = GraphicThemeTarget()
