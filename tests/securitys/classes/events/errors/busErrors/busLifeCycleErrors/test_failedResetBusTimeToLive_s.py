"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedResetBusTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetBusTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetBusTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetBusTimeToLive
    target = BusTarget()
