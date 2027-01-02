"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeSerializationErrors.failedDeserializeGraphicTheme import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeGraphicTheme_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeGraphicTheme

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeGraphicTheme
    target = GraphicThemeTarget()
