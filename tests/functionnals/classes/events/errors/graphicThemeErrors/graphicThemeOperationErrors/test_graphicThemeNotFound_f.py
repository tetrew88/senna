"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeOperationErrors.graphicThemeNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeNotFound
    target = GraphicThemeTarget()
