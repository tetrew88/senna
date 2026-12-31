"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorPriorityChanged
    target = ScenarioMonitorTarget()
    mothers = (MonitorPriorityChanged, ScenarioMonitorStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "scenarioMonitorStateEvent",
        "event": "scenario monitor priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor priority changed event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor priority changed event"
    }
