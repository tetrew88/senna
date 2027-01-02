"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeTagsErrors.failedUpdateGraphicThemeTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateGraphicThemeTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateGraphicThemeTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateGraphicThemeTags
    target = GraphicThemeTarget()
