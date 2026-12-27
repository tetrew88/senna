"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorExpired
    target = ProcessMonitorTarget()
    mothers = (MonitorExpired, ProcessMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "processMonitorLifeCycleEvent",
        "event": "process monitor expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor expired event",
        "classDescription": "class contained all basic information/functinality of a process monitor expired event"
    }
