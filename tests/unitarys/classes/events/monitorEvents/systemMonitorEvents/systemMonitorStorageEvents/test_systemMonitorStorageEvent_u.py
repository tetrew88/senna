"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStorageEvents.systemMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorStorageEvent
    target = SystemMonitorTarget()
    mothers = (MonitorStorageEvent, SystemMonitorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "systemMonitorStorageEvent",
        "event": "system monitor storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor storage event",
        "classDescription": "class contained all basic information/functinality of a system monitor storage event"
    }
