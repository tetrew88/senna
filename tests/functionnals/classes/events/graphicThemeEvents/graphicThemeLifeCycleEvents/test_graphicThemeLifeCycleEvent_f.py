"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeLifeCycleEvent
    target = GraphicThemeTarget()
