"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeAccessEvents.graphicThemeAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeAccessEvent
    target = GraphicThemeTarget()
