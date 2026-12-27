"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorDisabled
    target = NetworkMonitorTarget()
    mothers = (MonitorDisabled, NetworkMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkMonitorStateEvent",
        "event": "network monitor disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor disabled event",
        "classDescription": "class contained all basic information/functinality of a network monitor disabled event"
    }
