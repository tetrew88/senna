"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeReadOnlyError
    target = GraphicThemeTarget()
