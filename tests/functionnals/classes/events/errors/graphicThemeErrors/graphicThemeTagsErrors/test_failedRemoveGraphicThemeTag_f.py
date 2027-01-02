"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeTagsErrors.failedRemoveGraphicThemeTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveGraphicThemeTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveGraphicThemeTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveGraphicThemeTag
    target = GraphicThemeTarget()
