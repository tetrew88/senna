"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.graphicThemeExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeExpiredError
    target = GraphicThemeTarget()
