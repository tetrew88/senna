"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedChangeNetworkMonitorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeNetworkMonitorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeNetworkMonitorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeNetworkMonitorState
    target = NetworkMonitorTarget()
