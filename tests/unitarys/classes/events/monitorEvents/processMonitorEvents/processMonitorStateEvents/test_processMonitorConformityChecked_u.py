"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorConformityChecked
    target = ProcessMonitorTarget()
    mothers = (MonitorConformityChecked, ProcessMonitorStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "processMonitorStateEvent",
        "event": "process monitor conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor conformity checked event",
        "classDescription": "class contained all basic information/functinality of a process monitor conformity checked event"
    }
