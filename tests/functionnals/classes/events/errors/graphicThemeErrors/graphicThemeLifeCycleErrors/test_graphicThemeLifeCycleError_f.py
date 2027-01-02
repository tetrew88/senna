"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.graphicThemeLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeLifeCycleError
    target = GraphicThemeTarget()
