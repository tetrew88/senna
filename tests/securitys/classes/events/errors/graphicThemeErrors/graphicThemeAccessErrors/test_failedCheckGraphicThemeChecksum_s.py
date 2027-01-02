"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAccessErrors.failedCheckGraphicThemeChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckGraphicThemeChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckGraphicThemeChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckGraphicThemeChecksum
    target = GraphicThemeTarget()
