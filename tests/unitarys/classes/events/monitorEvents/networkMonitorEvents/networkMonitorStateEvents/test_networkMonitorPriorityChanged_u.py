"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorPriorityChanged
    target = NetworkMonitorTarget()
    mothers = (MonitorPriorityChanged, NetworkMonitorStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "networkMonitorStateEvent",
        "event": "network monitor priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor priority changed event",
        "classDescription": "class contained all basic information/functinality of a network monitor priority changed event"
    }
