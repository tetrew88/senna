"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStorageEvents.processMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorStorageEvent
    target = ProcessMonitorTarget()
    mothers = (MonitorStorageEvent, ProcessMonitorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "processMonitorStorageEvent",
        "event": "process monitor storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor storage event",
        "classDescription": "class contained all basic information/functinality of a process monitor storage event"
    }
