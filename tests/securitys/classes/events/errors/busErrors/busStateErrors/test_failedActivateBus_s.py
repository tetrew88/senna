"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedActivateBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateBus
    target = BusTarget()
