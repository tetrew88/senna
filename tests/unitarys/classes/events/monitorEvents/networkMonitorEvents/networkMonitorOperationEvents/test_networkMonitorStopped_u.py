"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorOperationEvents.networkMonitorStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorStopped
    target = NetworkMonitorTarget()
    mothers = (MonitorStopped, NetworkMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "networkMonitorOperationEvent",
        "event": "network monitor stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor stopped event",
        "classDescription": "class contained all basic information/functinality of a network monitor stopped event"
    }
