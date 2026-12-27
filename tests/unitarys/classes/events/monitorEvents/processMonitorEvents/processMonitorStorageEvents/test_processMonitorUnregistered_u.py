"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStorageEvents.processMonitorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorUnregistered
    target = ProcessMonitorTarget()
    mothers = (MonitorUnregistered, ProcessMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "processMonitorStorageEvent",
        "event": "process monitor unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor unregistered event",
        "classDescription": "class contained all basic information/functinality of a process monitor unregistered event"
    }
