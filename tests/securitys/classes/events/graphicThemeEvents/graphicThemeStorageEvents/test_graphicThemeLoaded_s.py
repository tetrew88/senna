"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeLoaded
    target = GraphicThemeTarget()
