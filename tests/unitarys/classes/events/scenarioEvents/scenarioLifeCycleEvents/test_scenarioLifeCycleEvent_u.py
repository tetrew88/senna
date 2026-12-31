"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioLifeCycleEvent
    target = ScenarioTarget()
    mothers = (ClassLifeCycleEvent, ScenarioEvent)
    defaultValues = {
        "eventType": "scenarioLifeCycleEvent",
        "event": "scenario life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario life cycle event",
        "classDescription": "class contained all basic information/functinality of a scenario life cycle event"
    }
