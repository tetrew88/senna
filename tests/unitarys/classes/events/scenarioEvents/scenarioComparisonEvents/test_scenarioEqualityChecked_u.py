"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioComparisonEvents.scenarioEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ScenarioEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ScenarioEqualityChecked
    target = ScenarioTarget()
    mothers = (ScenarioComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioComparisonEvent",
        "event": "scenario equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario equality checked event",
        "classDescription": "class contained all basic information/functinality of a scenario equality checked event"
    }
