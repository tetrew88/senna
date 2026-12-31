"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionModificationDenied
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "scenarioConditionStateEvent",
        "event": "scenario condition modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of scenario condition modification denied event",
        "classDescription": "class contained all basic information/functinality of a scenario condition modification denied event"
    }
