"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStorageEvents.processMonitorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorSaved
    target = ProcessMonitorTarget()
    mothers = (MonitorSaved, ProcessMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "processMonitorStorageEvent",
        "event": "process monitor saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor saved event",
        "classDescription": "class contained all basic information/functinality of a process monitor saved event"
    }
