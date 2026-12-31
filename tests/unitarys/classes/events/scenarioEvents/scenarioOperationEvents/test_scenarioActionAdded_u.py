"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioActionAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionAdded
    target = ScenarioTarget()
    mothers = (ScenarioOperationEvent,)
    defaultValues = {
        "scenarioActionName": "",
        "scenarioOperation": "addAction",
        "eventType": "scenarioOperationEvent",
        "event": "scenario action added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action added event",
        "classDescription": "class contained all basic information/functinality of a scenario action added event"
    }
