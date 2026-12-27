"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorInitialized
    target = NetworkMonitorTarget()
    mothers = (MonitorInitialized, NetworkMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "networkMonitorLifeCycleEvent",
        "event": "network monitor initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor initialized event",
        "classDescription": "class contained all basic information/functinality of a network monitor initialized event"
    }
