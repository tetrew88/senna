"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedCheckScenarioConditionConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckScenarioConditionConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioConditionConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckScenarioConditionConformity
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioConditionStateError",
        "event": "failed check scenario condition conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario condition conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario condition conformity error"
    }
