"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioModificationDenied
    target = ScenarioTarget()
    mothers = (ScenarioStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "scenarioStateEvent",
        "event": "scenario modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of scenario modification denied event",
        "classDescription": "class contained all basic information/functinality of a scenario modification denied event"
    }
