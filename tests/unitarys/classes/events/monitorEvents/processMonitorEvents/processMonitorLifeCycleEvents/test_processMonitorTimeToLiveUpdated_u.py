"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorTimeToLiveUpdated
    target = ProcessMonitorTarget()
    mothers = (MonitorTimeToLiveUpdated, ProcessMonitorLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "processMonitorLifeCycleEvent",
        "event": "process monitor time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor time to live updated event",
        "classDescription": "class contained all basic information/functinality of a process monitor time to live updated event"
    }
