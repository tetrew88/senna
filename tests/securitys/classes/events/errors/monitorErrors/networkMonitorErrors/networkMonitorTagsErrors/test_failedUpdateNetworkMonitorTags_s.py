"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorTagsErrors.failedUpdateNetworkMonitorTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkMonitorTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkMonitorTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkMonitorTags
    target = NetworkMonitorTarget()
