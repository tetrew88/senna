"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorTimeToLiveResetted
    target = ScenarioMonitorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (MonitorTimeToLiveResetted, ScenarioMonitorTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "scenarioMonitorLifeCycleEvent",
        "event": "scenario monitor time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor time to live resetted event"
    }
