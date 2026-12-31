"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorExpired
    target = ScenarioMonitorTarget()
    mothers = (MonitorExpired, ScenarioMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "scenarioMonitorLifeCycleEvent",
        "event": "scenario monitor expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor expired event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor expired event"
    }
