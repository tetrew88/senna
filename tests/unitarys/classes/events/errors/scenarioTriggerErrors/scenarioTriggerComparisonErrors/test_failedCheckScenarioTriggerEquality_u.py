"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerComparisonErrors.failedCheckScenarioTriggerEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckScenarioTriggerEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioTriggerEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckScenarioTriggerEquality
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioTriggerComparisonError",
        "event": "failed check scenario trigger equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario trigger equality error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario trigger equality error"
    }
