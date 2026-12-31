"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionLifeCycleEvent
    target = ScenarioActionTarget()
    mothers = (ClassLifeCycleEvent, ScenarioActionEvent)
    defaultValues = {
        "eventType": "scenarioActionLifeCycleEvent",
        "event": "scenario action life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action life cycle event",
        "classDescription": "class contained all basic information/functinality of a scenario action life cycle event"
    }
