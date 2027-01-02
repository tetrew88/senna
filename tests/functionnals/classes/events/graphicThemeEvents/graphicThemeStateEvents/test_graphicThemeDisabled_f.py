"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeDisabled
    target = GraphicThemeTarget()
