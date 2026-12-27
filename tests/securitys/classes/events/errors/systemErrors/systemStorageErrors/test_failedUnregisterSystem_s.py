"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedUnregisterSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterSystem
    target = SystemTarget()
