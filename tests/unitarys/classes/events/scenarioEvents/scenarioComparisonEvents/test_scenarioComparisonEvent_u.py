"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioComparisonEvents.scenarioComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ScenarioComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ScenarioComparisonEvent
    target = ScenarioTarget()
    mothers = (ClassComparisonEvent, ScenarioEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioComparisonEvent",
        "event": "scenario comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario comparison event",
        "classDescription": "class contained all basic information/functinality of a scenario comparison event"
    }
