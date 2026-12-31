"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionOperationEvents.scenarioActionOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionOperationEvent
    target = ScenarioActionTarget()
    mothers = (ScenarioActionEvent,)
    defaultValues = {
        "scenarioActionOperation": "",
        "eventType": "scenarioActionOperationEvent",
        "event": "scenario action operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action operation event",
        "classDescription": "class contained all basic information/functinality of all scenario action operation event of the core"
    }
