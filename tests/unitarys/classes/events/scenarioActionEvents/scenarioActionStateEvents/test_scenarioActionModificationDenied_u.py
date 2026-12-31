"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionModificationDenied
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "scenarioActionStateEvent",
        "event": "scenario action modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of scenario action modification denied event",
        "classDescription": "class contained all basic information/functinality of a scenario action modification denied event"
    }
