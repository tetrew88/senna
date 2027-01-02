"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeEvent
    target = GraphicThemeTarget()
