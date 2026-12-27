"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorAccessEvents.networkMonitorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorInspected
    target = NetworkMonitorTarget()
    mothers = (MonitorInspected, NetworkMonitorAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "networkMonitorAccessEvent",
        "event": "network monitor inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor inspected event",
        "classDescription": "class contained all basic information/functinality of a network monitor inspected event"
    }
