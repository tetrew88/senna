"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedResetBusTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetBusTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetBusTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetBusTimeToLive
    target = BusTarget()
