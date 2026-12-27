"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorInitialized
    target = ProcessMonitorTarget()
    mothers = (MonitorInitialized, ProcessMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "processMonitorLifeCycleEvent",
        "event": "process monitor initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor initialized event",
        "classDescription": "class contained all basic information/functinality of a process monitor initialized event"
    }
