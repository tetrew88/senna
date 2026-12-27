"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorLifeCycleEvent
    target = ProcessMonitorTarget()
    mothers = (MonitorLifeCycleEvent, ProcessMonitorEvent)
    defaultValues = {
        "eventType": "processMonitorLifeCycleEvent",
        "event": "process monitor life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor life cycle event",
        "classDescription": "class contained all basic information/functinality of a process monitor life cycle event"
    }
