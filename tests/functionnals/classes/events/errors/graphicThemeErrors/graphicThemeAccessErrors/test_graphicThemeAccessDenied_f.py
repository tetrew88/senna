"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAccessErrors.graphicThemeAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeAccessDenied
    target = GraphicThemeTarget()
