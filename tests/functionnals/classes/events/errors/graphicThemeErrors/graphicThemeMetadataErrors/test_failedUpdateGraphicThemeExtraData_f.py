"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeMetadataErrors.failedUpdateGraphicThemeExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateGraphicThemeExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateGraphicThemeExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateGraphicThemeExtraData
    target = GraphicThemeTarget()
