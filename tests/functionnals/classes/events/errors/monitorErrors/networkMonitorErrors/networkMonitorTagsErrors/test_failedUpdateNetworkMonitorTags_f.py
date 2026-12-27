"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorTagsErrors.failedUpdateNetworkMonitorTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkMonitorTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkMonitorTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkMonitorTags
    target = NetworkMonitorTarget()
