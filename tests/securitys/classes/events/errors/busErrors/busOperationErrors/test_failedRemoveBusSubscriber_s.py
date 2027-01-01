"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.failedRemoveBusSubscriber import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveBusSubscriber_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveBusSubscriber

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveBusSubscriber
    target = BusTarget()
