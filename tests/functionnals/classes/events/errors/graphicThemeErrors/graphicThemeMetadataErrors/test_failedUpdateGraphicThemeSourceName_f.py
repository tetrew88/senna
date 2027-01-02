"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeMetadataErrors.failedUpdateGraphicThemeSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateGraphicThemeSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateGraphicThemeSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateGraphicThemeSourceName
    target = GraphicThemeTarget()
