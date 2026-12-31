"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorComparisonErrors.scenarioMonitorComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioMonitorComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ScenarioMonitorComparisonError
    target = ScenarioMonitorTarget()
    mothers = (MonitorComparisonError, ScenarioMonitorError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioMonitorComparisonError",
        "event": "scenario monitor comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario monitor comparison error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor comparison error"
    }
