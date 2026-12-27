"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorOperationErrors.failedStopNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedStopMonitor, NetworkMonitorOperationError)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "networkMonitorOperationError",
        "event": "failed stop network monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed stop network monitor error"
    }
