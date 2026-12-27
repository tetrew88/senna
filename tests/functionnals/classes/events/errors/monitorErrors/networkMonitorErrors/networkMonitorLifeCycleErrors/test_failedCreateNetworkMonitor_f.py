"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedCreateNetworkMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateNetworkMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateNetworkMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateNetworkMonitor
    target = NetworkMonitorTarget()
