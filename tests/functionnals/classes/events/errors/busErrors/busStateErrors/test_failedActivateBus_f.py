"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedActivateBus import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateBus_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateBus

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateBus
    target = BusTarget()
