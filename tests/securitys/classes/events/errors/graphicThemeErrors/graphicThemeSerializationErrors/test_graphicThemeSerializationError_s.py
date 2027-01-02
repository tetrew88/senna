"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeSerializationErrors.graphicThemeSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeSerializationError
    target = GraphicThemeTarget()
