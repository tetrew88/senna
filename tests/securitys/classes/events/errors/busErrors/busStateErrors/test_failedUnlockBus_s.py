"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedUnlockBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockBus
    target = BusTarget()
