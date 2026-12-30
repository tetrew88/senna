"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorTimeToLiveUpdated
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorTimeToLiveUpdated, ProgrammedTaskMonitorLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "programmedTaskMonitorLifeCycleEvent",
        "event": "programmed task monitor time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor time to live updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor time to live updated event"
    }
