"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.graphicThemeExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeExpiredError
    target = GraphicThemeTarget()
