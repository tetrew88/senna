"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedCreateBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateBus
    target = BusTarget()
