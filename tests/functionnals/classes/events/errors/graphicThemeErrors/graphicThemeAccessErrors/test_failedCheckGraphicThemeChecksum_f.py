"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAccessErrors.failedCheckGraphicThemeChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckGraphicThemeChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckGraphicThemeChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckGraphicThemeChecksum
    target = GraphicThemeTarget()
