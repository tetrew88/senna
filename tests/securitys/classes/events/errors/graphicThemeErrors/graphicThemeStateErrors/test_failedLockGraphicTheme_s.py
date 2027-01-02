"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedLockGraphicTheme import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockGraphicTheme_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockGraphicTheme

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockGraphicTheme
    target = GraphicThemeTarget()
