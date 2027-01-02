"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeActivated
    target = GraphicThemeTarget()
