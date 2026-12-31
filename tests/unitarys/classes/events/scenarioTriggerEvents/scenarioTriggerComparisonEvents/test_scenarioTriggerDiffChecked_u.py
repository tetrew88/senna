"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerComparisonEvents.scenarioTriggerDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioTriggerDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ScenarioTriggerDiffChecked
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioTriggerComparisonEvent",
        "event": "scenario trigger diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger diff checked event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger diff checked event"
    }
