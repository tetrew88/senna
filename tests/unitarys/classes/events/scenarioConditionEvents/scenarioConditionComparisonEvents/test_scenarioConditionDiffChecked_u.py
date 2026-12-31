"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionComparisonEvents.scenarioConditionDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioConditionDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ScenarioConditionDiffChecked
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioConditionComparisonEvent",
        "event": "scenario condition diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition diff checked event",
        "classDescription": "class contained all basic information/functinality of a scenario condition diff checked event"
    }
