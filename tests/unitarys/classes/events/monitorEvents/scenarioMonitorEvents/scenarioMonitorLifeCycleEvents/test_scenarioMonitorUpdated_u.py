"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorUpdated
    target = ScenarioMonitorTarget()
    mothers = (MonitorUpdated, ScenarioMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "scenarioMonitorLifeCycleEvent",
        "event": "scenario monitor updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor updated event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor updated event"
    }
