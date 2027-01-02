"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStorageErrors.failedSaveChildMode import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveChildMode_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveChildMode

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveChildMode
    target = ChildModeTarget()
