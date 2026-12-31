"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioOperationEvent
    target = ScenarioTarget()
    mothers = (ScenarioEvent,)
    defaultValues = {
        "scenarioOperation": "",
        "eventType": "scenarioOperationEvent",
        "event": "scenario operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario operation event",
        "classDescription": "class contained all basic information/functinality of all scenario operation event of the core"
    }
