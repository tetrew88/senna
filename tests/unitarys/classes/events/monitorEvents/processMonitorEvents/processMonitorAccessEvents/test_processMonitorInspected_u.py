"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorAccessEvents.processMonitorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorInspected
    target = ProcessMonitorTarget()
    mothers = (MonitorInspected, ProcessMonitorAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "processMonitorAccessEvent",
        "event": "process monitor inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor inspected event",
        "classDescription": "class contained all basic information/functinality of a process monitor inspected event"
    }
