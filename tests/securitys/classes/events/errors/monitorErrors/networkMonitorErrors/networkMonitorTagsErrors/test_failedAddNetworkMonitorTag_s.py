"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorTagsErrors.failedAddNetworkMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddNetworkMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddNetworkMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddNetworkMonitorTag
    target = NetworkMonitorTarget()
