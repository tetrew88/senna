"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorSerializationErrors.failedDeserializeNetworkMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeNetworkMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeNetworkMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeNetworkMonitor
    target = NetworkMonitorTarget()
