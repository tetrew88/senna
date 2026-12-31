"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionComparisonEvents.scenarioConditionEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioConditionEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ScenarioConditionEqualityChecked
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioConditionComparisonEvent",
        "event": "scenario condition equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition equality checked event",
        "classDescription": "class contained all basic information/functinality of a scenario condition equality checked event"
    }
