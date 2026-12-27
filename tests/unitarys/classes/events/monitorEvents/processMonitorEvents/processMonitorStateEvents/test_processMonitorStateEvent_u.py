"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorStateEvent
    target = ProcessMonitorTarget()
    mothers = (MonitorStateEvent, ProcessMonitorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "processMonitorStateEvent",
        "event": "process monitor state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor state event",
        "classDescription": "class contained all basic information/functinality of a process monitor state event"
    }
