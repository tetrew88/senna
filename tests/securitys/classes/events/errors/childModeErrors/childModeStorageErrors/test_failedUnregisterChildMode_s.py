"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStorageErrors.failedUnregisterChildMode import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterChildMode_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterChildMode

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterChildMode
    target = ChildModeTarget()
