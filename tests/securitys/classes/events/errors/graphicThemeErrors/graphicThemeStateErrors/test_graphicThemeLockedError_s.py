"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeLockedError
    target = GraphicThemeTarget()
