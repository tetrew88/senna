"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorInitialized
    target = ScenarioMonitorTarget()
    mothers = (MonitorInitialized, ScenarioMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "scenarioMonitorLifeCycleEvent",
        "event": "scenario monitor initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor initialized event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor initialized event"
    }
