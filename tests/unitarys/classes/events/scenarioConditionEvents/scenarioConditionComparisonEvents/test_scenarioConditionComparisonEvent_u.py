"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionComparisonEvents.scenarioConditionComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioConditionComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ScenarioConditionComparisonEvent
    target = ScenarioConditionTarget()
    mothers = (ClassComparisonEvent, ScenarioConditionEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioConditionComparisonEvent",
        "event": "scenario condition comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition comparison event",
        "classDescription": "class contained all basic information/functinality of a scenario condition comparison event"
    }
