"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedInitializeBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeBus
    target = BusTarget()
