"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedUnlockChildMode import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockChildMode_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockChildMode

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockChildMode
    target = ChildModeTarget()
