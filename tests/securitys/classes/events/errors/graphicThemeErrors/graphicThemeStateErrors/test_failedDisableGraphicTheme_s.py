"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedDisableGraphicTheme import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableGraphicTheme_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableGraphicTheme

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableGraphicTheme
    target = GraphicThemeTarget()
