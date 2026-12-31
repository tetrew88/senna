"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioComparisonErrors.incompatibleScenarioComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleScenarioComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleScenarioComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleScenarioComparison
    target = ScenarioTarget()
    mothers = (ScenarioComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioComparisonError",
        "event": "incompatible scenario comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible scenario comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible scenario comparison error"
    }
