"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorLocked
    target = ScenarioMonitorTarget()
    mothers = (MonitorLocked, ScenarioMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioMonitorStateEvent",
        "event": "scenario monitor locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor locked event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor locked event"
    }
