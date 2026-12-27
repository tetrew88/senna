"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorOperationEvents.networkMonitorStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorStarted
    target = NetworkMonitorTarget()
    mothers = (MonitorStarted, NetworkMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "networkMonitorOperationEvent",
        "event": "network monitor started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor started event",
        "classDescription": "class contained all basic information/functinality of a network monitor started event"
    }
