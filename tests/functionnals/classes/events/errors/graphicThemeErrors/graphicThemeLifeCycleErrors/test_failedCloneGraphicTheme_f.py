"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedCloneGraphicTheme import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneGraphicTheme_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneGraphicTheme

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneGraphicTheme
    target = GraphicThemeTarget()
