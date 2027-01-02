"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeTagsErrors.failedAddGraphicThemeTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddGraphicThemeTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddGraphicThemeTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddGraphicThemeTag
    target = GraphicThemeTarget()
