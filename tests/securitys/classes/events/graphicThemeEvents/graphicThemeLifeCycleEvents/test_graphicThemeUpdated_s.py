"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeUpdated
    target = GraphicThemeTarget()
