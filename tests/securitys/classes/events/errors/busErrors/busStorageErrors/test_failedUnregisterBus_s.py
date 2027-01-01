"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStorageErrors.failedUnregisterBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterBus
    target = BusTarget()
