"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorUnlocked
    target = ScenarioMonitorTarget()
    mothers = (MonitorUnlocked, ScenarioMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioMonitorStateEvent",
        "event": "scenario monitor unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor unlocked event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor unlocked event"
    }
