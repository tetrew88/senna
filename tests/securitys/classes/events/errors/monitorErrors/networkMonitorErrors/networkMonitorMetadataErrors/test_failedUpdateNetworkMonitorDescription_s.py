"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorMetadataErrors.failedUpdateNetworkMonitorDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkMonitorDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkMonitorDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkMonitorDescription
    target = NetworkMonitorTarget()
