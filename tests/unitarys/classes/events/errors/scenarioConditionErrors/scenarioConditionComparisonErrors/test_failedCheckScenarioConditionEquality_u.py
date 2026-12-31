"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionComparisonErrors.failedCheckScenarioConditionEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckScenarioConditionEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioConditionEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckScenarioConditionEquality
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioConditionComparisonError",
        "event": "failed check scenario condition equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario condition equality error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario condition equality error"
    }
