"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorModificationDenied
    target = ProcessMonitorTarget()
    mothers = (MonitorModificationDenied, ProcessMonitorStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "processMonitorStateEvent",
        "event": "process monitor modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of process monitor modification denied event",
        "classDescription": "class contained all basic information/functinality of a process monitor modification denied event"
    }
