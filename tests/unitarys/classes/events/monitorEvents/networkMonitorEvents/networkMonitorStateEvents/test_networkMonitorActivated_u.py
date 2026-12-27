"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorActivated
    target = NetworkMonitorTarget()
    mothers = (MonitorActivated, NetworkMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkMonitorStateEvent",
        "event": "network monitor activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor activated event",
        "classDescription": "class contained all basic information/functinality of a network monitor activated event"
    }
