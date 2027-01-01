"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedUpdateBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBus
    target = BusTarget()
