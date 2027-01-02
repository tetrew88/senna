"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeStateEvent
    target = GraphicThemeTarget()
