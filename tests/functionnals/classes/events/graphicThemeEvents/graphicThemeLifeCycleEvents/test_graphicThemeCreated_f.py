"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeCreated
    target = GraphicThemeTarget()
