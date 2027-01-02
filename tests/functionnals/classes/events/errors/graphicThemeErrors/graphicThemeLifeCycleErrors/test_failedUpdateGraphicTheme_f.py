"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedUpdateGraphicTheme import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateGraphicTheme_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateGraphicTheme

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateGraphicTheme
    target = GraphicThemeTarget()
