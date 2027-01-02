"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStorageErrors.failedRegisterGraphicTheme import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterGraphicTheme_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterGraphicTheme

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterGraphicTheme
    target = GraphicThemeTarget()
