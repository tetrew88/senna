"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorLockedError
    target = ScenarioMonitorTarget()
    mothers = (MonitorLockedError, ScenarioMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioMonitorStateError",
        "event": "scenario monitor locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of scenario monitor locked error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor locked error"
    }
