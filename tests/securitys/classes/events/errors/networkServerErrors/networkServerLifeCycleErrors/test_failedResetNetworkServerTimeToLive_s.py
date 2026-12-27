"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedResetNetworkServerTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetNetworkServerTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetNetworkServerTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetNetworkServerTimeToLive
    target = NetworkServerTarget()
