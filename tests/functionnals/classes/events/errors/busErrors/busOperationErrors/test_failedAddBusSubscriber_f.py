"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.failedAddBusSubscriber import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddBusSubscriber_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddBusSubscriber

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddBusSubscriber
    target = BusTarget()
