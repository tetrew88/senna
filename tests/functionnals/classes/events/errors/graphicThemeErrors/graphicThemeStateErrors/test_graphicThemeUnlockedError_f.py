"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeUnlockedError
    target = GraphicThemeTarget()
