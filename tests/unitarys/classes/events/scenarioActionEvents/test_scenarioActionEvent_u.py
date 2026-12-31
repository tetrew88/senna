"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionEvent
    target = ScenarioActionTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "scenarioActionEvent",
        "event": "scenario action event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action event",
        "classDescription": "class contained all basic information/functinality of all scenario action event of the core"
    }
