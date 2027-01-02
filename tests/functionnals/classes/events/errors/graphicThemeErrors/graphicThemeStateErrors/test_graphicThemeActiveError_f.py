"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeActiveError
    target = GraphicThemeTarget()
