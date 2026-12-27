"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorOperationEvents.processMonitorStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorStarted
    target = ProcessMonitorTarget()
    mothers = (MonitorStarted, ProcessMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "processMonitorOperationEvent",
        "event": "process monitor started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor started event",
        "classDescription": "class contained all basic information/functinality of a process monitor started event"
    }
