"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeOperationEvents.graphicThemeOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeOperationEvent
    target = GraphicThemeTarget()
