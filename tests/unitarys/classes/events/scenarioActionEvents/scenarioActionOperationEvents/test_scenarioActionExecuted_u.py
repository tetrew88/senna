"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionOperationEvents.scenarioActionExecuted import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionExecuted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionExecuted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionExecuted
    target = ScenarioActionTarget()
    mothers = (ScenarioActionOperationEvent,)
    defaultValues = {
        "scenarioActionDuration": 0.0,
        "scenarioActionOperation": "end",
        "eventType": "scenarioActionOperationEvent",
        "event": "scenario action executed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action executed event",
        "classDescription": "class contained all basic information/functinality of a scenario action executed event"
    }
