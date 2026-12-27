"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAccessErrors.failedCheckNetworkMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNetworkMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNetworkMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNetworkMonitorChecksum
    target = NetworkMonitorTarget()
