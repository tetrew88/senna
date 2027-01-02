"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStorageErrors.failedRegisterGraphicTheme import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterGraphicTheme_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterGraphicTheme

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterGraphicTheme
    target = GraphicThemeTarget()
