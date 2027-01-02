"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedLockChildMode import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockChildMode_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockChildMode

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockChildMode
    target = ChildModeTarget()
