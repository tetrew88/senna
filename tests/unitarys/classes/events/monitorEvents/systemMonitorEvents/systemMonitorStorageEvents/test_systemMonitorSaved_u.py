"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStorageEvents.systemMonitorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorSaved
    target = SystemMonitorTarget()
    mothers = (MonitorSaved, SystemMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "systemMonitorStorageEvent",
        "event": "system monitor saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor saved event",
        "classDescription": "class contained all basic information/functinality of a system monitor saved event"
    }
