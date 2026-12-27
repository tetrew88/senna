"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStorageEvents.processMonitorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorRegistered
    target = ProcessMonitorTarget()
    mothers = (MonitorRegistered, ProcessMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "processMonitorStorageEvent",
        "event": "process monitor registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor registered event",
        "classDescription": "class contained all basic information/functinality of a process monitor registered event"
    }
