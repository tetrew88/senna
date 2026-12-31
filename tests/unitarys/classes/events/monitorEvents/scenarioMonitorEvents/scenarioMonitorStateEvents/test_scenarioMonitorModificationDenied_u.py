"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorModificationDenied
    target = ScenarioMonitorTarget()
    mothers = (MonitorModificationDenied, ScenarioMonitorStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "scenarioMonitorStateEvent",
        "event": "scenario monitor modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of scenario monitor modification denied event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor modification denied event"
    }
