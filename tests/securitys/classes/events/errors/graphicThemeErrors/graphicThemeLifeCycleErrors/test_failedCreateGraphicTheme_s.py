"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedCreateGraphicTheme import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateGraphicTheme_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateGraphicTheme

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateGraphicTheme
    target = GraphicThemeTarget()
