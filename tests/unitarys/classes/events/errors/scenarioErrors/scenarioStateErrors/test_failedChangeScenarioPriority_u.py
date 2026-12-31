"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedChangeScenarioPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeScenarioPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeScenarioPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeScenarioPriority
    target = ScenarioTarget()
    mothers = (ScenarioStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "scenarioStateError",
        "event": "failed change scenario priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change scenario priority error",
        "classDescription": "class contained all basic information/functinality of a failed change scenario priority error"
    }
