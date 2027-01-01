"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedUpdateBusTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBusTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBusTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBusTimeToLive
    target = BusTarget()
