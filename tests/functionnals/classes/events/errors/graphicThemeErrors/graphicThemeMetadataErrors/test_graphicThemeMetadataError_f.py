"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeMetadataErrors.graphicThemeMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeMetadataError
    target = GraphicThemeTarget()
