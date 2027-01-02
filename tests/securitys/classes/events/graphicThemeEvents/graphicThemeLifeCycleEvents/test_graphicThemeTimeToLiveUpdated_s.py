"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeTimeToLiveUpdated
    target = GraphicThemeTarget()
