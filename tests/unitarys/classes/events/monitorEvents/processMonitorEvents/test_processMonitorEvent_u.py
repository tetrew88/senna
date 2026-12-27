"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorEvent
    target = ProcessMonitorTarget()
    mothers = (MonitorEvent,)
    defaultValues = {
        "eventType": "processMonitorEvent",
        "event": "process monitor event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor event",
        "classDescription": "class contained all basic information/functinality of all process monitor event of the core"
    }
