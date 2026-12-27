"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorMetadataErrors.failedUpdateNetworkMonitorSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkMonitorSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkMonitorSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkMonitorSourceName
    target = NetworkMonitorTarget()
