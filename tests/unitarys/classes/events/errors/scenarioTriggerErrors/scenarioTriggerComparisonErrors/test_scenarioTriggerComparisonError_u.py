"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerComparisonErrors.scenarioTriggerComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioTriggerComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ScenarioTriggerComparisonError
    target = ScenarioTriggerTarget()
    mothers = (ClassComparisonError, ScenarioTriggerError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioTriggerComparisonError",
        "event": "scenario trigger comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario trigger comparison error",
        "classDescription": "class contained all basic information/functinality of all scenario trigger comparison error of the core"
    }
