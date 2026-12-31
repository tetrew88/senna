"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioEvent
    target = ScenarioTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "scenarioEvent",
        "event": "scenario event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario event",
        "classDescription": "class contained all basic information/functinality of all scenario event of the core"
    }
