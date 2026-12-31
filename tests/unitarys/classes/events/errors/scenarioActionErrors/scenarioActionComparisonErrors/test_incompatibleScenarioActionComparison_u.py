"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionComparisonErrors.incompatibleScenarioActionComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleScenarioActionComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleScenarioActionComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleScenarioActionComparison
    target = ScenarioActionTarget()
    mothers = (ScenarioActionComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioActionComparisonError",
        "event": "incompatible scenario action comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible scenario action comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible scenario action comparison error"
    }
