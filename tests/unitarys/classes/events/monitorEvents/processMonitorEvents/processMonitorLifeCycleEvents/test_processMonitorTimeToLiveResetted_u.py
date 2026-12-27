"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorTimeToLiveResetted
    target = ProcessMonitorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (MonitorTimeToLiveResetted, ProcessMonitorTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "processMonitorLifeCycleEvent",
        "event": "process monitor time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a process monitor time to live resetted event"
    }
