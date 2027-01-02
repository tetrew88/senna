"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeStateError
    target = GraphicThemeTarget()
