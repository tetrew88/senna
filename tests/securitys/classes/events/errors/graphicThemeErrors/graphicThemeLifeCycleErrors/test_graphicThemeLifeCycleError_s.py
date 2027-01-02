"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.graphicThemeLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeLifeCycleError
    target = GraphicThemeTarget()
