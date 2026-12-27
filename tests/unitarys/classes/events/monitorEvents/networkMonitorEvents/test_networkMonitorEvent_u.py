"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorEvent
    target = NetworkMonitorTarget()
    mothers = (MonitorEvent,)
    defaultValues = {
        "eventType": "networkMonitorEvent",
        "event": "network monitor event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor event",
        "classDescription": "class contained all basic information/functinality of all network monitor event of the core"
    }
