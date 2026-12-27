"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStorageEvents.networkMonitorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorSaved
    target = NetworkMonitorTarget()
    mothers = (MonitorSaved, NetworkMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "networkMonitorStorageEvent",
        "event": "network monitor saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor saved event",
        "classDescription": "class contained all basic information/functinality of a network monitor saved event"
    }
