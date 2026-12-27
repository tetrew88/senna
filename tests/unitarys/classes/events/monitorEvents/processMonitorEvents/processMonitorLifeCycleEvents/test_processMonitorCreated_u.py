"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorCreated
    target = ProcessMonitorTarget()
    mothers = (MonitorCreated, ProcessMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "processMonitorLifeCycleEvent",
        "event": "process monitor created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor created event",
        "classDescription": "class contained all basic information/functinality of a process monitor created event"
    }
