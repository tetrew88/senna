"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionComparisonErrors.scenarioConditionComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioConditionComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ScenarioConditionComparisonError
    target = ScenarioConditionTarget()
    mothers = (ClassComparisonError, ScenarioConditionError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioConditionComparisonError",
        "event": "scenario condition comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario condition comparison error",
        "classDescription": "class contained all basic information/functinality of all scenario condition comparison error of the core"
    }
