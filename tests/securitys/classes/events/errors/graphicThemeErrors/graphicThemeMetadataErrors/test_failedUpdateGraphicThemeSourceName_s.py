"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeMetadataErrors.failedUpdateGraphicThemeSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateGraphicThemeSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateGraphicThemeSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateGraphicThemeSourceName
    target = GraphicThemeTarget()
