"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorTagsErrors.failedRemoveNetworkMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveNetworkMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveNetworkMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveNetworkMonitorTag
    target = NetworkMonitorTarget()
