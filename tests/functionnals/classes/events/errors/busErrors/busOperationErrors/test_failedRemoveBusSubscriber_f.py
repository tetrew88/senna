"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.failedRemoveBusSubscriber import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveBusSubscriber_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveBusSubscriber

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveBusSubscriber
    target = BusTarget()
