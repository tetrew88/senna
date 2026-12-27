"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedUnlockSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockSystem
    target = SystemTarget()
