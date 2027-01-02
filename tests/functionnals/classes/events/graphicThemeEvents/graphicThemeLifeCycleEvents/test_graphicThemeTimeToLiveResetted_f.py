"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeTimeToLiveResetted
    target = GraphicThemeTarget()
