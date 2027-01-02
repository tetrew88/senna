"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedResetGraphicThemeTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetGraphicThemeTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetGraphicThemeTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetGraphicThemeTimeToLive
    target = GraphicThemeTarget()
