"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeEvent
    target = GraphicThemeTarget()
