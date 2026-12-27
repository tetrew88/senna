"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedInitializeNetworkMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeNetworkMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeNetworkMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeNetworkMonitor
    target = NetworkMonitorTarget()
