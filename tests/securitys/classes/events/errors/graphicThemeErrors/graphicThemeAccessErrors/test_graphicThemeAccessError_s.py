"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAccessErrors.graphicThemeAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeAccessError
    target = GraphicThemeTarget()
