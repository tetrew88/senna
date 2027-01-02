"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeOperationEvents.graphicThemeApplied import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeApplied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeApplied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeApplied
    target = GraphicThemeTarget()
