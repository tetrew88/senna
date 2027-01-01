"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedDisableBus import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableBus_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableBus

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableBus
    target = BusTarget()
