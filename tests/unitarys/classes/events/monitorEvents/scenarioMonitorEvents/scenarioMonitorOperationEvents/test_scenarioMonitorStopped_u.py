"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorOperationEvents.scenarioMonitorStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorStopped
    target = ScenarioMonitorTarget()
    mothers = (MonitorStopped, ScenarioMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "scenarioMonitorOperationEvent",
        "event": "scenario monitor stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor stopped event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor stopped event"
    }
