"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStorageEvents.networkMonitorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorUnregistered
    target = NetworkMonitorTarget()
    mothers = (MonitorUnregistered, NetworkMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "networkMonitorStorageEvent",
        "event": "network monitor unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor unregistered event",
        "classDescription": "class contained all basic information/functinality of a network monitor unregistered event"
    }
