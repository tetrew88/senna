"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerModificationDenied
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "scenarioTriggerStateEvent",
        "event": "scenario trigger modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of scenario trigger modification denied event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger modification denied event"
    }
