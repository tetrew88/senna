"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeNotConform
    target = GraphicThemeTarget()
