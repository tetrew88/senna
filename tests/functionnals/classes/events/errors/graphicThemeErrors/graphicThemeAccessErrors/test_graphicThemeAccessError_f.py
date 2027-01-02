"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAccessErrors.graphicThemeAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeAccessError
    target = GraphicThemeTarget()
