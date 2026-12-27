"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorLocked
    target = ProcessMonitorTarget()
    mothers = (MonitorLocked, ProcessMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "processMonitorStateEvent",
        "event": "process monitor locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor locked event",
        "classDescription": "class contained all basic information/functinality of a process monitor locked event"
    }
