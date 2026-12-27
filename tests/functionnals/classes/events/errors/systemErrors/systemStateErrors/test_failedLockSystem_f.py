"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedLockSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockSystem
    target = SystemTarget()
