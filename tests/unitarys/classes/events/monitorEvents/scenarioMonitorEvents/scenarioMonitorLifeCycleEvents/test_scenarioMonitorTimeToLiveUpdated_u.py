"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorTimeToLiveUpdated
    target = ScenarioMonitorTarget()
    mothers = (MonitorTimeToLiveUpdated, ScenarioMonitorLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "scenarioMonitorLifeCycleEvent",
        "event": "scenario monitor time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor time to live updated event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor time to live updated event"
    }
