"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorActivated
    target = ProcessMonitorTarget()
    mothers = (MonitorActivated, ProcessMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "processMonitorStateEvent",
        "event": "process monitor activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor activated event",
        "classDescription": "class contained all basic information/functinality of a process monitor activated event"
    }
