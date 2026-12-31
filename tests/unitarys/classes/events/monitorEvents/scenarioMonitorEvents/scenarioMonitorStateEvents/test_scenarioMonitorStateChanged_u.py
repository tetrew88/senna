"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorStateChanged
    target = ScenarioMonitorTarget()
    mothers = (MonitorStateChanged, ScenarioMonitorStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioMonitorStateEvent",
        "event": "scenario monitor state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor state changed event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor state changed event"
    }
