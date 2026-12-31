"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionComparisonErrors.failedCheckScenarioActionDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckScenarioActionDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioActionDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckScenarioActionDiff
    target = ScenarioActionTarget()
    mothers = (ScenarioActionComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioActionComparisonError",
        "event": "failed check scenario action diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario action diff error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario action diff error"
    }
