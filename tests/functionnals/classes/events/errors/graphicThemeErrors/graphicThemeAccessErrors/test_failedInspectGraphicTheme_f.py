"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAccessErrors.failedInspectGraphicTheme import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectGraphicTheme_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectGraphicTheme

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectGraphicTheme
    target = GraphicThemeTarget()
