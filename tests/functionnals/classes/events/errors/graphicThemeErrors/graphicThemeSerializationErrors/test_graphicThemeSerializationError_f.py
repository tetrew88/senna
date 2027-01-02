"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeSerializationErrors.graphicThemeSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeSerializationError
    target = GraphicThemeTarget()
