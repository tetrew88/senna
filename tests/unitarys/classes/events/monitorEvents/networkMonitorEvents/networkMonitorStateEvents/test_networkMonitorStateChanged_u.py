"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorStateChanged
    target = NetworkMonitorTarget()
    mothers = (MonitorStateChanged, NetworkMonitorStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "networkMonitorStateEvent",
        "event": "network monitor state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor state changed event",
        "classDescription": "class contained all basic information/functinality of a network monitor state changed event"
    }
