"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorOperationErrors.failedStartNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedStartMonitor, NetworkMonitorOperationError)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "networkMonitorOperationError",
        "event": "failed start network monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed start network monitor error"
    }
