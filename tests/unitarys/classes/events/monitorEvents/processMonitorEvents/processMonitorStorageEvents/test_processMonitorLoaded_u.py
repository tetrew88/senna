"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStorageEvents.processMonitorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorLoaded
    target = ProcessMonitorTarget()
    mothers = (MonitorLoaded, ProcessMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "processMonitorStorageEvent",
        "event": "process monitor loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor loaded event",
        "classDescription": "class contained all basic information/functinality of a process monitor loaded event"
    }
