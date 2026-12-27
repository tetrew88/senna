"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorTimeToLiveUpdated
    target = NetworkMonitorTarget()
    mothers = (MonitorTimeToLiveUpdated, NetworkMonitorLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "networkMonitorLifeCycleEvent",
        "event": "network monitor time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor time to live updated event",
        "classDescription": "class contained all basic information/functinality of a network monitor time to live updated event"
    }
