"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorOperationEvents.networkMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorOperationEvent
    target = NetworkMonitorTarget()
    mothers = (MonitorOperationEvent, NetworkMonitorEvent)
    defaultValues = {
        "monitorAction": "",
        "eventType": "networkMonitorOperationEvent",
        "event": "network monitor operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor operation event",
        "classDescription": "class contained all basic information/functinality of a network monitor operation event"
    }
