"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorAccessEvents.processMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorAccessEvent
    target = ProcessMonitorTarget()
    mothers = (MonitorAccessEvent, ProcessMonitorEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "processMonitorAccessEvent",
        "event": "process monitor access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor access event",
        "classDescription": "class contained all basic information/functinality of a process monitor access event"
    }
