"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeOperationErrors.failedApplyGraphicTheme import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedApplyGraphicTheme_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedApplyGraphicTheme

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedApplyGraphicTheme
    target = GraphicThemeTarget()
