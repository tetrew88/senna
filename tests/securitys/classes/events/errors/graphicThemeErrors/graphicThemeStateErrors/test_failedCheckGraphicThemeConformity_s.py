"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedCheckGraphicThemeConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckGraphicThemeConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckGraphicThemeConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckGraphicThemeConformity
    target = GraphicThemeTarget()
