"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeTagsErrors.failedAddGraphicThemeTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddGraphicThemeTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddGraphicThemeTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddGraphicThemeTag
    target = GraphicThemeTarget()
