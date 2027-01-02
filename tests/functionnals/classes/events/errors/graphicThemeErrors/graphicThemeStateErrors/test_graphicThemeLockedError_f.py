"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeLockedError
    target = GraphicThemeTarget()
