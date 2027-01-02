"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedActivateGraphicTheme import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateGraphicTheme_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateGraphicTheme

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateGraphicTheme
    target = GraphicThemeTarget()
