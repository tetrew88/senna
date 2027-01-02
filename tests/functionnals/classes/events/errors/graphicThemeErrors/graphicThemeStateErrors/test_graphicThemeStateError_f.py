"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeStateError
    target = GraphicThemeTarget()
