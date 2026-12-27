"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorCreated
    target = NetworkMonitorTarget()
    mothers = (MonitorCreated, NetworkMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "networkMonitorLifeCycleEvent",
        "event": "network monitor created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor created event",
        "classDescription": "class contained all basic information/functinality of a network monitor created event"
    }
