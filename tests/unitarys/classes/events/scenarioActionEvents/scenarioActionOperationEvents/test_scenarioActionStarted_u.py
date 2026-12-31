"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionOperationEvents.scenarioActionStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionStarted
    target = ScenarioActionTarget()
    mothers = (ScenarioActionOperationEvent,)
    defaultValues = {
        "scenarioActionOperation": "start",
        "eventType": "scenarioActionOperationEvent",
        "event": "scenario action started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action started event",
        "classDescription": "class contained all basic information/functinality of a scenario action started event"
    }
