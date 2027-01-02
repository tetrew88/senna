"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedDisableGraphicTheme import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableGraphicTheme_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableGraphicTheme

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableGraphicTheme
    target = GraphicThemeTarget()
