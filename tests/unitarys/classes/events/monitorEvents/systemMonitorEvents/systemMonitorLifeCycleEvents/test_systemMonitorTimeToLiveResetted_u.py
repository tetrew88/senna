"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorTimeToLiveResetted
    target = SystemMonitorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (MonitorTimeToLiveResetted, SystemMonitorTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "systemMonitorLifeCycleEvent",
        "event": "system monitor time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a system monitor time to live resetted event"
    }
