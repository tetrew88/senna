"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorSerializationErrors.failedSerializeNetworkMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeNetworkMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeNetworkMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeNetworkMonitor
    target = NetworkMonitorTarget()
