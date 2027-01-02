"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeLifeCycleEvent
    target = GraphicThemeTarget()
