"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedLockChildMode import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockChildMode_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockChildMode

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockChildMode
    target = ChildModeTarget()
