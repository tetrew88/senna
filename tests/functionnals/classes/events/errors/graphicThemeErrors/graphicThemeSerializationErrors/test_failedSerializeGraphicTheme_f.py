"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeSerializationErrors.failedSerializeGraphicTheme import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeGraphicTheme_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeGraphicTheme

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeGraphicTheme
    target = GraphicThemeTarget()
