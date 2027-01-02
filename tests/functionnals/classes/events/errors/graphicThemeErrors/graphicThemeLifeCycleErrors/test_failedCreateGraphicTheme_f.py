"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedCreateGraphicTheme import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateGraphicTheme_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateGraphicTheme

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateGraphicTheme
    target = GraphicThemeTarget()
