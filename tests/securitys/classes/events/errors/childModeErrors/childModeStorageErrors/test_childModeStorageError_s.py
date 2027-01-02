"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStorageErrors.childModeStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeStorageError
    target = ChildModeTarget()
