"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorComparisonErrors.incompatibleScenarioMonitorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleScenarioMonitorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleScenarioMonitorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleScenarioMonitorComparison
    target = ScenarioMonitorTarget()
    mothers = (IncompatibleMonitorComparison, ScenarioMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioMonitorComparisonError",
        "event": "incompatible scenario monitor comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible scenario monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible scenario monitor comparison error"
    }
