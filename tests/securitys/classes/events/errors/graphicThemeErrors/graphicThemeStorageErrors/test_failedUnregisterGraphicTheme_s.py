"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStorageErrors.failedUnregisterGraphicTheme import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterGraphicTheme_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterGraphicTheme

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterGraphicTheme
    target = GraphicThemeTarget()
