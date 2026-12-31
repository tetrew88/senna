"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionComparisonEvents.scenarioActionDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioActionDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ScenarioActionDiffChecked
    target = ScenarioActionTarget()
    mothers = (ScenarioActionComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioActionComparisonEvent",
        "event": "scenario action diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action diff checked event",
        "classDescription": "class contained all basic information/functinality of a scenario action diff checked event"
    }
