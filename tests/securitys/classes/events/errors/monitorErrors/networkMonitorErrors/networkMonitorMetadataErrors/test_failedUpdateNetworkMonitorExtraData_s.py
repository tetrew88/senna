"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorMetadataErrors.failedUpdateNetworkMonitorExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkMonitorExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkMonitorExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkMonitorExtraData
    target = NetworkMonitorTarget()
