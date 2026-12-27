"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorUpdated
    target = ProcessMonitorTarget()
    mothers = (MonitorUpdated, ProcessMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "processMonitorLifeCycleEvent",
        "event": "process monitor updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor updated event",
        "classDescription": "class contained all basic information/functinality of a process monitor updated event"
    }
