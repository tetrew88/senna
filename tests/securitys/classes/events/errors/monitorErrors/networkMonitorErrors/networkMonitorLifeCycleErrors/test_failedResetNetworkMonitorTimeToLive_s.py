"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedResetNetworkMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetNetworkMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetNetworkMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetNetworkMonitorTimeToLive
    target = NetworkMonitorTarget()
