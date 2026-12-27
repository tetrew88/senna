"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStorageEvents.systemMonitorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorUnregistered
    target = SystemMonitorTarget()
    mothers = (MonitorUnregistered, SystemMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "systemMonitorStorageEvent",
        "event": "system monitor unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor unregistered event",
        "classDescription": "class contained all basic information/functinality of a system monitor unregistered event"
    }
