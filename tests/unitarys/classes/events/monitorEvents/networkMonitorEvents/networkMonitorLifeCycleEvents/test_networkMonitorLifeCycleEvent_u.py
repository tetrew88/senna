"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorLifeCycleEvent
    target = NetworkMonitorTarget()
    mothers = (MonitorLifeCycleEvent, NetworkMonitorEvent)
    defaultValues = {
        "eventType": "networkMonitorLifeCycleEvent",
        "event": "network monitor life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor life cycle event",
        "classDescription": "class contained all basic information/functinality of a network monitor life cycle event"
    }
