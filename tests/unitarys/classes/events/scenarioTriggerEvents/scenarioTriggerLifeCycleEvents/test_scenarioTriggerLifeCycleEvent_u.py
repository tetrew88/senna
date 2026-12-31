"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerLifeCycleEvent
    target = ScenarioTriggerTarget()
    mothers = (ClassLifeCycleEvent, ScenarioTriggerEvent)
    defaultValues = {
        "eventType": "scenarioTriggerLifeCycleEvent",
        "event": "scenario trigger life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger life cycle event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger life cycle event"
    }
