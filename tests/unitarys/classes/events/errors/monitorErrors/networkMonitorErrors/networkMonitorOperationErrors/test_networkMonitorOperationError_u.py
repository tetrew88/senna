"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorOperationErrors.networkMonitorOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorOperationError
    target = NetworkMonitorTarget()
    mothers = (MonitorOperationError, NetworkMonitorError)
    defaultValues = {
        "monitorAction": "",
        "eventType": "networkMonitorOperationError",
        "event": "network monitor operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor operation error",
        "classDescription": "class contained all basic information/functinality of a network monitor operation error"
    }
