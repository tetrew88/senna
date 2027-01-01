"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.failedStopBus import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopBus_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopBus

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopBus
    target = BusTarget()
