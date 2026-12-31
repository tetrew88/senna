"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionComparisonErrors.failedCheckScenarioActionEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckScenarioActionEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioActionEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckScenarioActionEquality
    target = ScenarioActionTarget()
    mothers = (ScenarioActionComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioActionComparisonError",
        "event": "failed check scenario action equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario action equality error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario action equality error"
    }
