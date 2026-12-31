"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorDisabled
    target = ScenarioMonitorTarget()
    mothers = (MonitorDisabled, ScenarioMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioMonitorStateEvent",
        "event": "scenario monitor disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor disabled event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor disabled event"
    }
