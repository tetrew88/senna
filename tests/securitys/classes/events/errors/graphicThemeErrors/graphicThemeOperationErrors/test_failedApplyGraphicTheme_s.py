"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeOperationErrors.failedApplyGraphicTheme import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedApplyGraphicTheme_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedApplyGraphicTheme

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedApplyGraphicTheme
    target = GraphicThemeTarget()
