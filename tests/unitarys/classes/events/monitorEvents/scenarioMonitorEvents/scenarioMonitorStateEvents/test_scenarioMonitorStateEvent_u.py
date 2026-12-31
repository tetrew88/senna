"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorStateEvent
    target = ScenarioMonitorTarget()
    mothers = (MonitorStateEvent, ScenarioMonitorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioMonitorStateEvent",
        "event": "scenario monitor state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor state event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor state event"
    }
