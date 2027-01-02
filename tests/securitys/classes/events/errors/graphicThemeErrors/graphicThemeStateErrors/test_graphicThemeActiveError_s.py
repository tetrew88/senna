"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeActiveError
    target = GraphicThemeTarget()
