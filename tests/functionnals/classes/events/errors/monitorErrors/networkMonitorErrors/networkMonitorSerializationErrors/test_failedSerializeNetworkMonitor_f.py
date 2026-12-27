"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorSerializationErrors.failedSerializeNetworkMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeNetworkMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeNetworkMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeNetworkMonitor
    target = NetworkMonitorTarget()
