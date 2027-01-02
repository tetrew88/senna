"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeMetadataErrors.failedUpdateGraphicThemeDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateGraphicThemeDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateGraphicThemeDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateGraphicThemeDescription
    target = GraphicThemeTarget()
