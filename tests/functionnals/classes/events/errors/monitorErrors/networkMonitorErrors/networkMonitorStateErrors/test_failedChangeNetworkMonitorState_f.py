"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedChangeNetworkMonitorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeNetworkMonitorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeNetworkMonitorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeNetworkMonitorState
    target = NetworkMonitorTarget()
