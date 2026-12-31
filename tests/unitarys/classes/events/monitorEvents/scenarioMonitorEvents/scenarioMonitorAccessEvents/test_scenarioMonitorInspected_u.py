"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorAccessEvents.scenarioMonitorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorInspected
    target = ScenarioMonitorTarget()
    mothers = (MonitorInspected, ScenarioMonitorAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "scenarioMonitorAccessEvent",
        "event": "scenario monitor inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor inspected event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor inspected event"
    }
