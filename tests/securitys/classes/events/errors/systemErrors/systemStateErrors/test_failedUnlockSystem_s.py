"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedUnlockSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockSystem
    target = SystemTarget()
