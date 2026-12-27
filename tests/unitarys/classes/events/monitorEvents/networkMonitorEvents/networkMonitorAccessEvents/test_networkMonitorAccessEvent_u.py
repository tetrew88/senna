"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorAccessEvents.networkMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorAccessEvent
    target = NetworkMonitorTarget()
    mothers = (MonitorAccessEvent, NetworkMonitorEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "networkMonitorAccessEvent",
        "event": "network monitor access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor access event",
        "classDescription": "class contained all basic information/functinality of a network monitor access event"
    }
