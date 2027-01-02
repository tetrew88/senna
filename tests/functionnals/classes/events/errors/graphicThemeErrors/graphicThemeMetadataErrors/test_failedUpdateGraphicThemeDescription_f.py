"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeMetadataErrors.failedUpdateGraphicThemeDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateGraphicThemeDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateGraphicThemeDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateGraphicThemeDescription
    target = GraphicThemeTarget()
