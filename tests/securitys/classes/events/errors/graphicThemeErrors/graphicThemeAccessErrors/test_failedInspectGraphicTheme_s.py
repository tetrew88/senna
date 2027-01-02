"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAccessErrors.failedInspectGraphicTheme import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectGraphicTheme_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectGraphicTheme

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectGraphicTheme
    target = GraphicThemeTarget()
