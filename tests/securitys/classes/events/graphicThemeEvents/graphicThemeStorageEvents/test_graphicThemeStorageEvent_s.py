"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeStorageEvent
    target = GraphicThemeTarget()
