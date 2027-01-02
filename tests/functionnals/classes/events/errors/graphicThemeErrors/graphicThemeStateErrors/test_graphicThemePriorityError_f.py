"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemePriorityError
    target = GraphicThemeTarget()
