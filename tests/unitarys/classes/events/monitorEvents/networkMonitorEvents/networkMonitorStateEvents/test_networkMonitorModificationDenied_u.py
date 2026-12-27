"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorModificationDenied
    target = NetworkMonitorTarget()
    mothers = (MonitorModificationDenied, NetworkMonitorStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "networkMonitorStateEvent",
        "event": "network monitor modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of network monitor modification denied event",
        "classDescription": "class contained all basic information/functinality of a network monitor modification denied event"
    }
