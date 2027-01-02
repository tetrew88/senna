"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedUnlockGraphicTheme import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockGraphicTheme_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockGraphicTheme

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockGraphicTheme
    target = GraphicThemeTarget()
