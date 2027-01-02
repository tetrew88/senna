"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedChangeGraphicThemeState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeGraphicThemeState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeGraphicThemeState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeGraphicThemeState
    target = GraphicThemeTarget()
