"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedUpdateNetworkMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkMonitorTimeToLive
    target = NetworkMonitorTarget()
