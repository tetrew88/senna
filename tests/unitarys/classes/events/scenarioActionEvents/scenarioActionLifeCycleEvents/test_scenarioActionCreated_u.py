"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionCreated
    target = ScenarioActionTarget()
    mothers = (ScenarioActionLifeCycleEvent,)
    defaultValues = {
        "eventType": "scenarioActionLifeCycleEvent",
        "event": "scenario action created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action created event",
        "classDescription": "class contained all basic information/functinality of a scenario action created event"
    }
