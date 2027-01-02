"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeSaved
    target = GraphicThemeTarget()
