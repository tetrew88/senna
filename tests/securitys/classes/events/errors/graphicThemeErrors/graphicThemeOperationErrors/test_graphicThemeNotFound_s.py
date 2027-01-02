"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeOperationErrors.graphicThemeNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeNotFound
    target = GraphicThemeTarget()
