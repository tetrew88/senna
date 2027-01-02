"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeUpdated
    target = GraphicThemeTarget()
