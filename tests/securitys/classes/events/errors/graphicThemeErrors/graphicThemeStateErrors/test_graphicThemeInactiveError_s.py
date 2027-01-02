"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeInactiveError
    target = GraphicThemeTarget()
