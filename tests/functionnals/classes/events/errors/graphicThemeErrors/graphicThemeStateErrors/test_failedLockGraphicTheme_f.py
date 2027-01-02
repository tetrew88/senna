"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedLockGraphicTheme import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockGraphicTheme_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockGraphicTheme

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockGraphicTheme
    target = GraphicThemeTarget()
