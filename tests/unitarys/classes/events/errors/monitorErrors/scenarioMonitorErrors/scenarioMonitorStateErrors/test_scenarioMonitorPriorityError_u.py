"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorPriorityError
    target = ScenarioMonitorTarget()
    mothers = (MonitorPriorityError, ScenarioMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "scenarioMonitorStateError",
        "event": "scenario monitor priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of scenario monitor priority error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor priority error"
    }
