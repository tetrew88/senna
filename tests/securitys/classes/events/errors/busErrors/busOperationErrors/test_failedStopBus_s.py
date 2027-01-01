"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.failedStopBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopBus
    target = BusTarget()
