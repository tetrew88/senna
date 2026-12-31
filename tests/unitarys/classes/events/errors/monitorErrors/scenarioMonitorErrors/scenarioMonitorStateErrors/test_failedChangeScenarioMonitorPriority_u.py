"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedChangeScenarioMonitorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeScenarioMonitorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeScenarioMonitorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeScenarioMonitorPriority
    target = ScenarioMonitorTarget()
    mothers = (FailedChangeMonitorPriority, ScenarioMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "scenarioMonitorStateError",
        "event": "failed change scenario monitor priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change scenario monitor priority error",
        "classDescription": "class contained all basic information/functinality of a failed change scenario monitor priority error"
    }
