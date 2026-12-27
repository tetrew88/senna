"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedLockSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockSystem
    target = SystemTarget()
