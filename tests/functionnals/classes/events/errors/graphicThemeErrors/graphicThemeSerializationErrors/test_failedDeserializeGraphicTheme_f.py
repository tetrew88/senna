"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeSerializationErrors.failedDeserializeGraphicTheme import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeGraphicTheme_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeGraphicTheme

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeGraphicTheme
    target = GraphicThemeTarget()
