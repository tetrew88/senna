"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedUpdateBusTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBusTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBusTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBusTimeToLive
    target = BusTarget()
