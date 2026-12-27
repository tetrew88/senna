"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorUnlocked
    target = NetworkMonitorTarget()
    mothers = (MonitorUnlocked, NetworkMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkMonitorStateEvent",
        "event": "network monitor unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor unlocked event",
        "classDescription": "class contained all basic information/functinality of a network monitor unlocked event"
    }
