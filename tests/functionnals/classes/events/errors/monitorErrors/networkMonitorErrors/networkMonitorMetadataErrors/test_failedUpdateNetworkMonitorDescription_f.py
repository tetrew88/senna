"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorMetadataErrors.failedUpdateNetworkMonitorDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkMonitorDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkMonitorDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkMonitorDescription
    target = NetworkMonitorTarget()
