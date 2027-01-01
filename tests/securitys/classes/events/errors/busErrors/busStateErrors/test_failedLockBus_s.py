"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedLockBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockBus
    target = BusTarget()
