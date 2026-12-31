"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorComparisonErrors.failedCheckScenarioMonitorDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckScenarioMonitorDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioMonitorDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckScenarioMonitorDiff
    target = ScenarioMonitorTarget()
    mothers = (FailedCheckMonitorDiff, ScenarioMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioMonitorComparisonError",
        "event": "failed check scenario monitor diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario monitor diff error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario monitor diff error"
    }
