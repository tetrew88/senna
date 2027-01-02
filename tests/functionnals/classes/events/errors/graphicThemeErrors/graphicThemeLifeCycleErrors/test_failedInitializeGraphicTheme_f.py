"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedInitializeGraphicTheme import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeGraphicTheme_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeGraphicTheme

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeGraphicTheme
    target = GraphicThemeTarget()
