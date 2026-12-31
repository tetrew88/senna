"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorLifeCycleEvent
    target = ScenarioMonitorTarget()
    mothers = (MonitorLifeCycleEvent, ScenarioMonitorEvent)
    defaultValues = {
        "eventType": "scenarioMonitorLifeCycleEvent",
        "event": "scenario monitor life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor life cycle event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor life cycle event"
    }
