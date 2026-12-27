"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorTimeToLiveResetted
    target = NetworkMonitorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (MonitorTimeToLiveResetted, NetworkMonitorTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "networkMonitorLifeCycleEvent",
        "event": "network monitor time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a network monitor time to live resetted event"
    }
