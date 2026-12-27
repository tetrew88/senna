"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorUnlocked
    target = ProcessMonitorTarget()
    mothers = (MonitorUnlocked, ProcessMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "processMonitorStateEvent",
        "event": "process monitor unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor unlocked event",
        "classDescription": "class contained all basic information/functinality of a process monitor unlocked event"
    }
