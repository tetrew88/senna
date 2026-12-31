"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioComparisonErrors.failedCheckScenarioEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckScenarioEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckScenarioEquality
    target = ScenarioTarget()
    mothers = (ScenarioComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioComparisonError",
        "event": "failed check scenario equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario equality error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario equality error"
    }
