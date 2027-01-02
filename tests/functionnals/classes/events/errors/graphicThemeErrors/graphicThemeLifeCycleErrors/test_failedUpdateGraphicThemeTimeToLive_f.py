"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedUpdateGraphicThemeTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateGraphicThemeTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateGraphicThemeTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateGraphicThemeTimeToLive
    target = GraphicThemeTarget()
