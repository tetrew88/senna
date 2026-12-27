"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStorageEvents.networkMonitorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorLoaded
    target = NetworkMonitorTarget()
    mothers = (MonitorLoaded, NetworkMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "networkMonitorStorageEvent",
        "event": "network monitor loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor loaded event",
        "classDescription": "class contained all basic information/functinality of a network monitor loaded event"
    }
