"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeInactiveError
    target = GraphicThemeTarget()
