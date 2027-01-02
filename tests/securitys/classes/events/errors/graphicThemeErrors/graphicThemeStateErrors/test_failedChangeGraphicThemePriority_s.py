"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedChangeGraphicThemePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeGraphicThemePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeGraphicThemePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeGraphicThemePriority
    target = GraphicThemeTarget()
