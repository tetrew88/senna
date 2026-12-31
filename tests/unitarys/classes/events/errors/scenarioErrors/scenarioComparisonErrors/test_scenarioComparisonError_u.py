"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioComparisonErrors.scenarioComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ScenarioComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ScenarioComparisonError
    target = ScenarioTarget()
    mothers = (ClassComparisonError, ScenarioError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioComparisonError",
        "event": "scenario comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario comparison error",
        "classDescription": "class contained all basic information/functinality of all scenario comparison error of the core"
    }
