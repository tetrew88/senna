"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedUpdateGraphicThemeTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateGraphicThemeTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateGraphicThemeTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateGraphicThemeTimeToLive
    target = GraphicThemeTarget()
