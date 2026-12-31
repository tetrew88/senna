"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerComparisonErrors.incompatibleScenarioTriggerComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleScenarioTriggerComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleScenarioTriggerComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleScenarioTriggerComparison
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioTriggerComparisonError",
        "event": "incompatible scenario trigger comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible scenario trigger comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible scenario trigger comparison error"
    }
