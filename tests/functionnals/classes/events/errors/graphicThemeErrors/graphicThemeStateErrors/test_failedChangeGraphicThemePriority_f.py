"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedChangeGraphicThemePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeGraphicThemePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeGraphicThemePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeGraphicThemePriority
    target = GraphicThemeTarget()
