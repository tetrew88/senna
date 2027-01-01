"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.failedStartBus import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartBus_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartBus

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartBus
    target = BusTarget()
