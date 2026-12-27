"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedCloneNetworkMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneNetworkMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneNetworkMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneNetworkMonitor
    target = NetworkMonitorTarget()
