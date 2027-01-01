"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedDisableBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableBus
    target = BusTarget()
