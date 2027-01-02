"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeError
    target = GraphicThemeTarget()
