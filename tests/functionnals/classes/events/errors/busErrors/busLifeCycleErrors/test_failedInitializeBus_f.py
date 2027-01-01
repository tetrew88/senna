"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedInitializeBus import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeBus_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeBus

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeBus
    target = BusTarget()
