"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorStateChanged
    target = ProcessMonitorTarget()
    mothers = (MonitorStateChanged, ProcessMonitorStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "processMonitorStateEvent",
        "event": "process monitor state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor state changed event",
        "classDescription": "class contained all basic information/functinality of a process monitor state changed event"
    }
