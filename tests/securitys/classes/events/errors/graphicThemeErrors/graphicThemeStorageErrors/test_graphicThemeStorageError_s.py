"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStorageErrors.graphicThemeStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeStorageError
    target = GraphicThemeTarget()
