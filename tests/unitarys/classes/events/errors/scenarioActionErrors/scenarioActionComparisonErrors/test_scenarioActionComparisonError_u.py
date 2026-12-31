"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionComparisonErrors.scenarioActionComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioActionComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ScenarioActionComparisonError
    target = ScenarioActionTarget()
    mothers = (ClassComparisonError, ScenarioActionError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioActionComparisonError",
        "event": "scenario action comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario action comparison error",
        "classDescription": "class contained all basic information/functinality of all scenario action comparison error of the core"
    }
