"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAccessErrors.graphicThemeAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeAccessDenied
    target = GraphicThemeTarget()
