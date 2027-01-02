"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeTimeToLiveResetted
    target = GraphicThemeTarget()
