"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeTagsErrors.failedRemoveGraphicThemeTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveGraphicThemeTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveGraphicThemeTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveGraphicThemeTag
    target = GraphicThemeTarget()
