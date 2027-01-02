"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStorageErrors.graphicThemeStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeStorageError
    target = GraphicThemeTarget()
