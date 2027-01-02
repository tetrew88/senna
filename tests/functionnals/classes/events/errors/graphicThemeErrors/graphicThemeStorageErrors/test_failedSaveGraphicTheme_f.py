"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStorageErrors.failedSaveGraphicTheme import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveGraphicTheme_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveGraphicTheme

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveGraphicTheme
    target = GraphicThemeTarget()
