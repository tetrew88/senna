"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedChangeGraphicThemeState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeGraphicThemeState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeGraphicThemeState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeGraphicThemeState
    target = GraphicThemeTarget()
