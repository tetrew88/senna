"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeConformityChecked
    target = GraphicThemeTarget()
