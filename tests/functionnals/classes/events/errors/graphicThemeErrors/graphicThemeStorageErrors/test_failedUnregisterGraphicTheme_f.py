"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStorageErrors.failedUnregisterGraphicTheme import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterGraphicTheme_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterGraphicTheme

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterGraphicTheme
    target = GraphicThemeTarget()
