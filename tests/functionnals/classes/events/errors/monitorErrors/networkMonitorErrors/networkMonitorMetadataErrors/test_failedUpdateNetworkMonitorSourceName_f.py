"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorMetadataErrors.failedUpdateNetworkMonitorSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkMonitorSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkMonitorSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkMonitorSourceName
    target = NetworkMonitorTarget()
