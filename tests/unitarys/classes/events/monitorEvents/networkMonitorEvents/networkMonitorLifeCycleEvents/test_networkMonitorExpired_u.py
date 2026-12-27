"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorExpired
    target = NetworkMonitorTarget()
    mothers = (MonitorExpired, NetworkMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "networkMonitorLifeCycleEvent",
        "event": "network monitor expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor expired event",
        "classDescription": "class contained all basic information/functinality of a network monitor expired event"
    }
