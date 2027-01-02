"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedCheckGraphicThemeConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckGraphicThemeConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckGraphicThemeConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckGraphicThemeConformity
    target = GraphicThemeTarget()
