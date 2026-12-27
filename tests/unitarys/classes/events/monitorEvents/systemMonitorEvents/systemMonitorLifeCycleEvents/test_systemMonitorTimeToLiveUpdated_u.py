"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorTimeToLiveUpdated
    target = SystemMonitorTarget()
    mothers = (MonitorTimeToLiveUpdated, SystemMonitorLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "systemMonitorLifeCycleEvent",
        "event": "system monitor time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor time to live updated event",
        "classDescription": "class contained all basic information/functinality of a system monitor time to live updated event"
    }
