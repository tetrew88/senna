"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedUpdateNetworkServerTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkServerTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkServerTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkServerTimeToLive
    target = NetworkServerTarget()
