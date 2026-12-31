"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionComparisonEvents.scenarioActionComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioActionComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ScenarioActionComparisonEvent
    target = ScenarioActionTarget()
    mothers = (ClassComparisonEvent, ScenarioActionEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioActionComparisonEvent",
        "event": "scenario action comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action comparison event",
        "classDescription": "class contained all basic information/functinality of a scenario action comparison event"
    }
