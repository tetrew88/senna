"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeSerializationEvents.graphicThemeSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeSerializationEvent
    target = GraphicThemeTarget()
