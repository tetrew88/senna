"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeStateEvent
    target = GraphicThemeTarget()
