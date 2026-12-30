"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorTimeToLiveResetted
    target = ProgrammedTaskMonitorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (MonitorTimeToLiveResetted, ProgrammedTaskMonitorTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "programmedTaskMonitorLifeCycleEvent",
        "event": "programmed task monitor time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor time to live resetted event"
    }
