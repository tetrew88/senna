"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionComparisonErrors.incompatibleScenarioConditionComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleScenarioConditionComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleScenarioConditionComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleScenarioConditionComparison
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioConditionComparisonError",
        "event": "incompatible scenario condition comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible scenario condition comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible scenario condition comparison error"
    }
