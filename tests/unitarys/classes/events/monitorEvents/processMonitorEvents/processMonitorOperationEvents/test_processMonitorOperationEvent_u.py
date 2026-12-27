"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorOperationEvents.processMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorOperationEvent
    target = ProcessMonitorTarget()
    mothers = (MonitorOperationEvent, ProcessMonitorEvent)
    defaultValues = {
        "monitorAction": "",
        "eventType": "processMonitorOperationEvent",
        "event": "process monitor operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor operation event",
        "classDescription": "class contained all basic information/functinality of a process monitor operation event"
    }
