"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeMetadataErrors.graphicThemeMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeMetadataError
    target = GraphicThemeTarget()
