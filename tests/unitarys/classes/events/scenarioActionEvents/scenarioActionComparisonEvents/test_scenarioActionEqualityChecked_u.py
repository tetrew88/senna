"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionComparisonEvents.scenarioActionEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioActionEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ScenarioActionEqualityChecked
    target = ScenarioActionTarget()
    mothers = (ScenarioActionComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioActionComparisonEvent",
        "event": "scenario action equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action equality checked event",
        "classDescription": "class contained all basic information/functinality of a scenario action equality checked event"
    }
