"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStorageErrors.failedLoadGraphicTheme import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadGraphicTheme_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadGraphicTheme

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadGraphicTheme
    target = GraphicThemeTarget()
