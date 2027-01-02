"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeStorageEvent
    target = GraphicThemeTarget()
