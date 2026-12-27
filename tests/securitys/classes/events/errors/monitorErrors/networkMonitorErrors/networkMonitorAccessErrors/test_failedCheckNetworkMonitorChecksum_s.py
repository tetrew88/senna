"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAccessErrors.failedCheckNetworkMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNetworkMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNetworkMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNetworkMonitorChecksum
    target = NetworkMonitorTarget()
