"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedCloneNetworkMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneNetworkMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneNetworkMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneNetworkMonitor
    target = NetworkMonitorTarget()
