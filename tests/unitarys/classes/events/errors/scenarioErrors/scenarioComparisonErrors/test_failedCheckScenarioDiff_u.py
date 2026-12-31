"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioComparisonErrors.failedCheckScenarioDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckScenarioDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckScenarioDiff
    target = ScenarioTarget()
    mothers = (ScenarioComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioComparisonError",
        "event": "failed check scenario diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario diff error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario diff error"
    }
