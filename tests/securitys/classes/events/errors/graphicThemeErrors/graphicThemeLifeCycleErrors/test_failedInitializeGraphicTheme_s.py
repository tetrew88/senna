"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedInitializeGraphicTheme import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeGraphicTheme_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeGraphicTheme

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeGraphicTheme
    target = GraphicThemeTarget()
