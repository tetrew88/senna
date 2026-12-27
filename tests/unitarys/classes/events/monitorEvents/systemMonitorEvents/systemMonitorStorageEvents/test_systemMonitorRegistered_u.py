"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStorageEvents.systemMonitorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorRegistered
    target = SystemMonitorTarget()
    mothers = (MonitorRegistered, SystemMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "systemMonitorStorageEvent",
        "event": "system monitor registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor registered event",
        "classDescription": "class contained all basic information/functinality of a system monitor registered event"
    }
