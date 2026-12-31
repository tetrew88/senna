"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorActivated
    target = ScenarioMonitorTarget()
    mothers = (MonitorActivated, ScenarioMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioMonitorStateEvent",
        "event": "scenario monitor activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor activated event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor activated event"
    }
