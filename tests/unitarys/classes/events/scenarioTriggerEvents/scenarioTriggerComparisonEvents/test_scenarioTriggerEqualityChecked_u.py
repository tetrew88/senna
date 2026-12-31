"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerComparisonEvents.scenarioTriggerEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioTriggerEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ScenarioTriggerEqualityChecked
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioTriggerComparisonEvent",
        "event": "scenario trigger equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger equality checked event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger equality checked event"
    }
