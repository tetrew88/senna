"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedResetNetworkMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetNetworkMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetNetworkMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetNetworkMonitorTimeToLive
    target = NetworkMonitorTarget()
