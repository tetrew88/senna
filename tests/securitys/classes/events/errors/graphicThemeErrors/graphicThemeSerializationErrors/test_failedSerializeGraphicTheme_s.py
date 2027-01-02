"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeSerializationErrors.failedSerializeGraphicTheme import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeGraphicTheme_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeGraphicTheme

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeGraphicTheme
    target = GraphicThemeTarget()
