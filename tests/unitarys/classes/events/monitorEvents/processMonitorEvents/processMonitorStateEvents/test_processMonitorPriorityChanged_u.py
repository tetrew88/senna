"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorPriorityChanged
    target = ProcessMonitorTarget()
    mothers = (MonitorPriorityChanged, ProcessMonitorStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "processMonitorStateEvent",
        "event": "process monitor priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor priority changed event",
        "classDescription": "class contained all basic information/functinality of a process monitor priority changed event"
    }
