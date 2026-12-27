"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStorageEvents.systemMonitorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorLoaded
    target = SystemMonitorTarget()
    mothers = (MonitorLoaded, SystemMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "systemMonitorStorageEvent",
        "event": "system monitor loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor loaded event",
        "classDescription": "class contained all basic information/functinality of a system monitor loaded event"
    }
