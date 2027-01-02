"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeTimeToLiveUpdated
    target = GraphicThemeTarget()
