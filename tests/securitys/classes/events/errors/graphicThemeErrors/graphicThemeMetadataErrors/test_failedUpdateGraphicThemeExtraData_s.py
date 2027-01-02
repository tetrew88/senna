"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeMetadataErrors.failedUpdateGraphicThemeExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateGraphicThemeExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateGraphicThemeExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateGraphicThemeExtraData
    target = GraphicThemeTarget()
