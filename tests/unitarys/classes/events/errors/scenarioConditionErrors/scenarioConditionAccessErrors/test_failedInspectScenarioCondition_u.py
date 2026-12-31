"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAccessErrors.failedInspectScenarioCondition import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectScenarioCondition_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectScenarioCondition

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectScenarioCondition
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "scenarioConditionAccessError",
        "event": "failed inspect scenario condition",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect scenario condition error",
        "classDescription": "class contained all basic information/functinality of a failed inspect scenario condition error"
    }
