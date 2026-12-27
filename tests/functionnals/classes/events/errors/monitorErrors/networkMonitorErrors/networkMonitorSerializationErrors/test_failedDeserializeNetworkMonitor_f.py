"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorSerializationErrors.failedDeserializeNetworkMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeNetworkMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeNetworkMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeNetworkMonitor
    target = NetworkMonitorTarget()
