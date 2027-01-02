"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemePriorityError
    target = GraphicThemeTarget()
