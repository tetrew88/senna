"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeComparisonErrors.failedCheckGraphicThemeDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckGraphicThemeDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckGraphicThemeDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckGraphicThemeDiff
    target = GraphicThemeTarget()
