"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStorageErrors.failedLoadGraphicTheme import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadGraphicTheme_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadGraphicTheme

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadGraphicTheme
    target = GraphicThemeTarget()
