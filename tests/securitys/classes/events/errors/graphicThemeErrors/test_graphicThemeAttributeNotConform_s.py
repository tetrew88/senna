"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeAttributeNotConform
    target = GraphicThemeTarget()
