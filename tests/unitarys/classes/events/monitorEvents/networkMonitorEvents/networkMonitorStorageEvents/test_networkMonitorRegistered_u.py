"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStorageEvents.networkMonitorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorRegistered
    target = NetworkMonitorTarget()
    mothers = (MonitorRegistered, NetworkMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "networkMonitorStorageEvent",
        "event": "network monitor registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor registered event",
        "classDescription": "class contained all basic information/functinality of a network monitor registered event"
    }
