"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedRegisterSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterSystem
    target = SystemTarget()
