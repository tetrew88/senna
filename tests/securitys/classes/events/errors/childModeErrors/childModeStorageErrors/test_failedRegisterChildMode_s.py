"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStorageErrors.failedRegisterChildMode import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterChildMode_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterChildMode

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterChildMode
    target = ChildModeTarget()
