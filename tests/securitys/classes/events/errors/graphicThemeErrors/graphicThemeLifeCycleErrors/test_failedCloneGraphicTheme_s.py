"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedCloneGraphicTheme import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneGraphicTheme_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneGraphicTheme

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneGraphicTheme
    target = GraphicThemeTarget()
