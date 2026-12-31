"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorComparisonErrors.failedCheckScenarioMonitorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckScenarioMonitorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioMonitorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckScenarioMonitorEquality
    target = ScenarioMonitorTarget()
    mothers = (FailedCheckMonitorEquality, ScenarioMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioMonitorComparisonError",
        "event": "failed check scenario monitor equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario monitor equality error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario monitor equality error"
    }
