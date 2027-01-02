"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeTagsErrors.graphicThemeTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeTagsError
    target = GraphicThemeTarget()
