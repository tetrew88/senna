"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorCreated
    target = ScenarioMonitorTarget()
    mothers = (MonitorCreated, ScenarioMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "scenarioMonitorLifeCycleEvent",
        "event": "scenario monitor created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor created event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor created event"
    }
