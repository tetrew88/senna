"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioComparisonEvents.scenarioDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ScenarioDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ScenarioDiffChecked
    target = ScenarioTarget()
    mothers = (ScenarioComparisonEvent,)
    hiddenAttributes = ("scenarioActions",)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioComparisonEvent",
        "event": "scenario diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario diff checked event",
        "classDescription": "class contained all basic information/functinality of a scenario diff checked event"
    }
