"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorOperationEvents.scenarioMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorOperationEvent
    target = ScenarioMonitorTarget()
    mothers = (MonitorOperationEvent, ScenarioMonitorEvent)
    defaultValues = {
        "monitorAction": "",
        "eventType": "scenarioMonitorOperationEvent",
        "event": "scenario monitor operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor operation event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor operation event"
    }
