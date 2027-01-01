"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.failedAddBusSubscriber import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddBusSubscriber_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddBusSubscriber

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddBusSubscriber
    target = BusTarget()
