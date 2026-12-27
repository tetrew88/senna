"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorLocked
    target = NetworkMonitorTarget()
    mothers = (MonitorLocked, NetworkMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkMonitorStateEvent",
        "event": "network monitor locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor locked event",
        "classDescription": "class contained all basic information/functinality of a network monitor locked event"
    }
