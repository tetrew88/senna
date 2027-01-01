"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStorageErrors.failedSaveBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveBus
    target = BusTarget()
