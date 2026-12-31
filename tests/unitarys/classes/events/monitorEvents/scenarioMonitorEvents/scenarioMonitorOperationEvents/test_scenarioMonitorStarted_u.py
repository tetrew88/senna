"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorOperationEvents.scenarioMonitorStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorStarted
    target = ScenarioMonitorTarget()
    mothers = (MonitorStarted, ScenarioMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "scenarioMonitorOperationEvent",
        "event": "scenario monitor started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor started event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor started event"
    }
