"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeOperationEvents.graphicThemeOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeOperationEvent
    target = GraphicThemeTarget()
