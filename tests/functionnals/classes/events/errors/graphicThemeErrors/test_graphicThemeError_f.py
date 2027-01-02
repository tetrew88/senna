"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeError
    target = GraphicThemeTarget()
