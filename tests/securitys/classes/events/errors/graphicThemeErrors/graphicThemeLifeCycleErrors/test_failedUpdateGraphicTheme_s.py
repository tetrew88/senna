"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedUpdateGraphicTheme import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateGraphicTheme_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateGraphicTheme

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateGraphicTheme
    target = GraphicThemeTarget()
