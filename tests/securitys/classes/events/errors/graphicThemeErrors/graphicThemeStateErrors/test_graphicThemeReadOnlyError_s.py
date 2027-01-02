"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeReadOnlyError
    target = GraphicThemeTarget()
