"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorOperationEvents.processMonitorStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorStopped
    target = ProcessMonitorTarget()
    mothers = (MonitorStopped, ProcessMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "processMonitorOperationEvent",
        "event": "process monitor stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor stopped event",
        "classDescription": "class contained all basic information/functinality of a process monitor stopped event"
    }
