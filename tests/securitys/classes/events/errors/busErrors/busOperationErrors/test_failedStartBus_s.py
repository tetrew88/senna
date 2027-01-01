"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.failedStartBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartBus
    target = BusTarget()
