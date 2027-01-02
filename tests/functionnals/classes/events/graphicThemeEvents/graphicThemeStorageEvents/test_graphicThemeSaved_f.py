"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeSaved
    target = GraphicThemeTarget()
