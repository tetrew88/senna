"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeTagsErrors.failedUpdateGraphicThemeTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateGraphicThemeTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateGraphicThemeTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateGraphicThemeTags
    target = GraphicThemeTarget()
