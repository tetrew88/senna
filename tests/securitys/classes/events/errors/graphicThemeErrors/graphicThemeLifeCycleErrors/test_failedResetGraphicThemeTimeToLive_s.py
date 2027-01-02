"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedResetGraphicThemeTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetGraphicThemeTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetGraphicThemeTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetGraphicThemeTimeToLive
    target = GraphicThemeTarget()
