"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStorageEvents.networkMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorStorageEvent
    target = NetworkMonitorTarget()
    mothers = (MonitorStorageEvent, NetworkMonitorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "networkMonitorStorageEvent",
        "event": "network monitor storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor storage event",
        "classDescription": "class contained all basic information/functinality of a network monitor storage event"
    }
