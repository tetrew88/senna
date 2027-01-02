"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeNotConform
    target = GraphicThemeTarget()
