"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedUnlockBus import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockBus_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockBus

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockBus
    target = BusTarget()
