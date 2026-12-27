"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorStateEvent
    target = NetworkMonitorTarget()
    mothers = (MonitorStateEvent, NetworkMonitorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "networkMonitorStateEvent",
        "event": "network monitor state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor state event",
        "classDescription": "class contained all basic information/functinality of a network monitor state event"
    }
