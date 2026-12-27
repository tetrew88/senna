"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorDisabled
    target = ProcessMonitorTarget()
    mothers = (MonitorDisabled, ProcessMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "processMonitorStateEvent",
        "event": "process monitor disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor disabled event",
        "classDescription": "class contained all basic information/functinality of a process monitor disabled event"
    }
