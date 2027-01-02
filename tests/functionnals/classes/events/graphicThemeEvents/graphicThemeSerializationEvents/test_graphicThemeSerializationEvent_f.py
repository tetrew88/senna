"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeSerializationEvents.graphicThemeSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeSerializationEvent
    target = GraphicThemeTarget()
