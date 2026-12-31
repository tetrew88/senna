"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorConformityChecked
    target = ScenarioMonitorTarget()
    mothers = (MonitorConformityChecked, ScenarioMonitorStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioMonitorStateEvent",
        "event": "scenario monitor conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor conformity checked event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor conformity checked event"
    }
