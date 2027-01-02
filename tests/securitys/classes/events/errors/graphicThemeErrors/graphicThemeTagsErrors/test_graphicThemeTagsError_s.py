"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeTagsErrors.graphicThemeTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeTagsError
    target = GraphicThemeTarget()
